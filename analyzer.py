from packet_capture import PacketCapture
from visualizer import Visualizer

def main():
    print("="*50)
    print("  NETWORK TRAFFIC ANALYZER")
    print("="*50)
    print("This tool watches your internet traffic!\n")
    
    catcher = PacketCapture()
    
    # Ask how many packets to catch
    try:
        count = int(input("How many packets to catch? (try 50): "))
    except:
        count = 50
        print("Using default: 50 packets")
    
    # Start catching
    print(f"\n Catching {count} packets... (this may take a moment)\n")
    catcher.start_capture(count=count)
    
    # Save data
    df = catcher.get_dataframe()
    df.to_csv('captured_packets.csv', index=False)
    print("\n Saved data to 'captured_packets.csv'\n")
    
    # Show report
    artist = Visualizer(df)
    artist.print_summary()
    
    # Ask for charts
    print("\n Would you like to see charts?")
    show = input("   Type 'yes' for charts, or press Enter to skip: ").lower().strip()
    
    if show in ['yes', 'y', '1', 'true']:
        print("\n Generating beautiful charts...\n")
        artist.show_protocol_pie()
        artist.show_top_talkers()
        print("\n Charts saved!")
    else:
        print("\n  Skipping charts.")
    
    print("\n" + "="*50)
    print(" ALL DONE!")
    print("="*50)
    print("Files in your folder:")
    print("    captured_packets.csv")
    print("    protocol_chart.png")
    print("    top_talkers.png")
    print("="*50)

if __name__ == "__main__":
    main()