def top_5_artists(file_path):
    # Open the CSV file
    file = open(file_path, "r", encoding="latin-1")
    
    # Skip the header line
    header = file.readline()
    
    # Dictionary to store total streams per artist
    artist_streams = {}

    # Go through each line in the file
    for line in file:
        # Remove spaces and split by commas
        parts = line.strip().split(",")
        
        # Skip lines that don't have enough columns
        if len(parts) < 3:
            continue
        
        # Artist name (usually the 2nd column)
        artist = parts[1].strip('"')
        
        # Streams (usually the last column)
        try:
            streams = int(parts[-1])
        except:
            continue
        
        # Add streams to the artist's total
        if artist in artist_streams:
            artist_streams[artist] += streams
        else:
            artist_streams[artist] = streams

    # Close the file
    file.close()

    # Convert dictionary into a list of [artist, streams]
    artist_list = []
    for artist in artist_streams:
        artist_list.append([artist, artist_streams[artist]])

    # Simple manual sorting (no imports)
    for i in range(len(artist_list)):
        for j in range(i + 1, len(artist_list)):
            if artist_list[j][1] > artist_list[i][1]:
                artist_list[i], artist_list[j] = artist_list[j], artist_list[i]

    # Print the top 5 artists
    print("Top 5 Most Popular Artists:")
    for i in range(5):
        print(i + 1, "-", artist_list[i][0], "-", artist_list[i][1], "streams")

file_path = "/Users/khush/Downloads/spotify-2023.csv"
top_5_artists(file_path)
 # type: ignore