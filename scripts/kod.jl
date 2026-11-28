using Random
using DelimitedFiles
using LinearAlgebra
using Random
using Statistics

# Losowanie rozkąłd jednostajny
function losuj_punkty(N::Int, a::Real, b::Real)
    punkty = a .+ (b - a) .* rand(N)
    return punkty
end

# Obliczanie odstępów energetycznych
function gen_s(E)
    s = zeros(Float64, length(E) - 1)
    for i in 1:length(s)
        s[i] = E[i+1] - E[i]
    end
    return s
end

# Obliczanie gap ratio
function gen_r(s)
    r = zeros(Float64, length(s) - 1)
    for i in 1:length(r)
        r[i] = min(s[i], s[i+1]) / max(s[i], s[i+1])
    end
    return r
end

# Generowanie znormalizowanego histogramu
function gen_histogram(dane, bin::Real)
    N_bin = max(1, ceil(Int, maximum(dane) / bin)) # Liczba przedziałów histogramu
    s_values = (collect(1:N_bin) .- 0.5) .* bin # Środki przedziałów

    histogram = zeros(Float64, N_bin)
    for x in dane
        i = min(floor(Int, x / bin) + 1, N_bin)
        histogram[i] += 1
    end
    histogram ./= length(dane) * bin # noramalizacja
    return hcat(s_values, histogram)
end

# Transformacja Boxa-Mullera
function box_muller(u1::Real, u2::Real)
    z1 = sqrt(-2 * log(u1)) * cos(2π * u2)
    z2 = sqrt(-2 * log(u1)) * sin(2π * u2)
    return z1, z2
end

# Generowanie znormalizowanego histogramu dla liczb dodatnich i ujemnych
function gen_histogram_Gauss(dane, bin::Real)
    i_min = floor(Int, minimum(dane) / bin)
    i_max = floor(Int, maximum(dane) / bin)
    N_bin = i_max - i_min + 1 # Liczba przedziałów histogramu
    z_values = (collect(i_min:i_max) .+ 0.5) .* bin # Środki przedziałów

    histogram = zeros(Float64, N_bin)
    for x in dane
        i = floor(Int, x / bin) - i_min + 1
        histogram[i] += 1
    end
    histogram ./= length(dane) * bin # Normalizacja
    return hcat(z_values, histogram)
end

# Generowanie Hamiltonianu GOE
function gen_ham_GOE(L::Int)
    H = randn(L, L)
    H = (H + H') / 2
    return H
end

# Generowanie diagonalnego Hamiltonianu losowego D
function gen_ham_diagonalny(L::Int)
    E = losuj_punkty(L, 0.0, 1.0)
    H = Diagonal(E)
    return H
end

# Wybór środkowych 85% widma energetycznego
function wybierz_widmo(E)
    L = length(E)
    if L == 2
        return E
    end
    N_srodek = max(3, floor(Int, 0.85 * L))
    i_min = (L - N_srodek) ÷ 2 + 1
    i_max = i_min + N_srodek - 1
    return E[i_min:i_max]
end

# Zapis do pliku .data
function save_data(data, filename)
    folder = raw"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
    filename *= ".data"
    filepath = joinpath(folder, filename)
    writedlm(filepath, data)
    println("Zapisano do pliku:")
    println(filepath)
end

####################################################################################################################
function main()
    # # zad 1
    # N_values = [100, 1000, 10000, 100000, 1000000]
    # bin_s = 0.05 # stała szerokość binu
    # bin_r = 0.01 # stała szerokość binu

    # for N in N_values
    #     println("\nObliczenia dla N = ", N)
    #     Random.seed!()

    #     E = losuj_punkty(N, 0.0, 100.0) # Losowanie poziomów energetycznych
    #     sort!(E) # Sortowanie poziomów w kolejności rosnącej

    #     s = gen_s(E) # Obliczanie znormalizowanych odstępów
    #     s ./= mean(s) # normalizazacja
    #     r = gen_r(s) # Obliczanie gap ratio

    #     histogram_s = gen_histogram(s, bin_s)
    #     save_data(histogram_s, "histogram_s_N$(N)_bin$(bin_s)")
    #     histogram_r = gen_histogram(r, bin_r)
    #     save_data(histogram_r, "hist_histogram_uniform_N$(N)_bin$(bin_r)")
    # end

    # # zad 1.5
    # N_values = [100, 1000, 10000, 100000, 1000000, 10000000]
    # bin_z = 0.05
    # for N in N_values
    #     println("\nObliczenia dla N = ", N)
    #     u1 = losuj_punkty(N, 0.0, 1.0)
    #     u2 = losuj_punkty(N, 0.0, 1.0)
    #     z1 = zeros(Float64, N)
    #     z2 = zeros(Float64, N)

    #     # pętla z transforamcją Boxa_Mullera
    #     for i in 1:N
    #         while u1[i] == 0.0
    #             u1[i] = rand()
    #         end
    #         while u2[i] == 0.0
    #             u2[i] = rand()
    #         end
    #         z1[i], z2[i] = box_muller(u1[i], u2[i])
    #     end
    #     histogram_z1 = gen_histogram_Gauss(z1, bin_z)
    #     save_data(histogram_z1, "histogram_z_1_N$(N)_bin$(bin_z)")
    #     histogram_z2 = gen_histogram_Gauss(z2, bin_z)
    #     save_data(histogram_z2, "histogram_z_2_N$(N)_bin$(bin_z)")
    # end

    # # zad 2 
    # R = 1000 # Liczba realizacji
    # bin_s = 0.05
    # bin_r = 0.01 
    # #rozmiary macierzy
    # #L_values = [2, 3, 4, 7, 10, 80, 200]
    # L_values = [3, 4, 5, 6, 7, 8, 10, 12, 15, 18, 21, 27, 33, 40, 50, 60, 75, 90, 110, 135, 165, 205, 255, 305, 370, 450, 550, 675, 825, 1000]

    # # do zapisów tablice 
    # L_r = Int[]
    # ln_L_r =  Float64[]
    # r_mean = Float64[] # Srednie r 
    # R_values = Int[] 

    # for L in L_values
    #     println("\nObliczenia dla L = ", L)
    #     #ektory zbierające wyniki ze wszystkich wyloaowaych realizacji
    #     s_all = Float64[]
    #     r_all = Float64[]

    #     #Zmijesznei liczby realizacji dal wiekszych macierzy niz 500
    #     if L > 500
    #         R = 500
    #     else
    #         R = 1000
    #     end

    #     for realizacja in 1:R
    #         H = gen_ham_GOE(L)
    #         E = eigvals(Symmetric(H))
    #         sort!(E)
    #         E = wybierz_widmo(E) # Wybór środkowych 85% widma

    #         # Obliczanie odstępów energetycznych s_i = E_{i+1} - E_i 
    #         s = gen_s(E)
    #         append!(s_all, s)
    #         # Obliczanie gap ratio
    #         if L >= 3 # żeby był choć jedej punkt
    #             r = gen_r(s)
    #             append!(r_all, r)
    #         end
    #     end
    #         #Liczenie średdniej
    #         if L >= 3
    #             push!(L_r, L)
    #             push!(ln_L_r, log(L))
    #             push!(r_mean, mean(r_all))
    #             push!(R_values, R)
    #         end
    #     # s_all ./= mean(s_all) # Normalizacja odstępów po wszystkich realizacji

    #     # histogram_s = gen_histogram(s_all, bin_s)
    #     # save_data(histogram_s, "histogram_s_GOE_L$(L)_R$(R)_bin$(bin_s)")
    #     # if L >= 3
    #     #     histogram_r = gen_histogram(r_all, bin_r)
    #     #     save_data(histogram_r, "histogram_r_GOE_L$(L)_R$(R)_bin$(bin_r)")
    #     # end
    # end
    # save_data(hcat(L_r, ln_L_r, r_mean, R_values), "r_mean_GOE")

    # zad 3 
    # R = 200 # Liczba realizacji
    # bin_s = 0.05
    # bin_r = 0.01 
    # #rozmiary macierzy
    # L_values = [20, 50, 100, 500, 1000]
    # eta_values = [1e-6, 2e-6, 5e-6, 1e-5, 2e-5, 5e-5, 1e-4, 2e-4, 5e-4, 1e-3, 2e-3, 5e-3, 1e-2, 2e-2, 5e-2, 1e-1, 2e-1, 5e-1, 1.0]

    # # do zapisów tablice 
    # L_r = Int[]
    # eta_r = Float64[]
    # ln_eta_r = Float64[]
    # r_mean = Float64[] # Srednie r 
    # R_values = Int[] 

    # for L in L_values
    #     println("\nObliczenia dla L = ", L)
    #     for eta in eta_values
    #         #ektory zbierające wyniki ze wszystkich wyloaowaych realizacji
    #         s_all = Float64[]
    #         r_all = Float64[]

    #         for realizacja in 1:R
    #             H = gen_ham_GOE(L)
    #             D = gen_ham_diagonalny(L)
    #             M = (1-eta) * D + eta * H
    #             E = eigvals(Symmetric(M))
    #             sort!(E)
    #             E = wybierz_widmo(E) # Wybór środkowych 85% widma

    #             # Obliczanie odstępów energetycznych s_i = E_{i+1} - E_i 
    #             s = gen_s(E)
    #             s ./= mean(s)
    #             append!(s_all, s)
    #             # Obliczanie gap ratio
    #             if L >= 3 # żeby był choć jedej punkt
    #                 r = gen_r(s)
    #                 append!(r_all, r)
    #             end
    #         end

    #         #Liczenie średdniej
    #         if L >= 3
    #             push!(L_r, L)
    #             push!(eta_r, eta)
    #             push!(ln_eta_r, log(eta))
    #             push!(r_mean, mean(r_all))
    #             push!(R_values, R)
    #         end

    #         # robienie histogramów dla L = 500 i kilku wybranych et
    #         if L == 500 && eta in [1e-5, 1e-4, 5e-4, 1e-2]
    #             histogram_s = gen_histogram(s_all, bin_s)
    #             save_data(histogram_s, "histogram_s_mix_L$(L)_eta$(eta)_R$(R)_bin$(bin_s)")
    #             histogram_r = gen_histogram(r_all, bin_r)
    #             save_data(histogram_r, "histogram_r_mix_L$(L)_eta$(eta)_R$(R)_bin$(bin_r)")
    #         end
    #     end
    #     save_data(hcat(L_r, eta_r, ln_eta_r, r_mean, R_values), "r_mean_mix_GOE")
    # end
end
main()