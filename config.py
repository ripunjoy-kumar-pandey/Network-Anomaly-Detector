DISPLAY_COLUMNS = [
    "dur",
    "proto",
    "service",
    "state",
    "spkts",
    "dpkts",
    "sbytes",
    "dbytes",
    "rate",
]
MODEL_COLUMNS = [
    "dur",
    "spkts",
    "dpkts",
    "sbytes",
    "dbytes",
    "rate",
    "sttl",
    "dttl",
    "sload",
    "dload",
    "sinpkt",
    "dinpkt",
    "sjit",
    "djit",
    "tcprtt",
    "synack",
    "ackdat",
    "ct_srv_dst",
    "ct_dst_ltm"
]

IGNORE_COLUMNS = [
    "id",
    "label",
    "attack_cat"
]

HEATMAP_COLUMNS = [
    "dur",
    "spkts",
    "dpkts",
    "sbytes",
    "dbytes",
    "rate",
    "sload",
    "dload",
    "sttl",
    "dttl",
    "ct_srv_dst",
    "ct_dst_ltm"
]