# Quiz dành riêng cho trang "Ôn siêu gọn"
# Mỗi ý then chốt: Dễ → TB → Điền chỗ → Tự luận (4 bước liền nhau)

GON_TOPICS = [
    {
        "id": 101,
        "title": "Định nghĩa Cloud Computing",
        "key": "Mô hình cung cấp tài nguyên CNTT (máy chủ, lưu trữ, mạng, phần mềm) qua Internet, theo yêu cầu, trả tiền theo mức dùng (pay-as-you-go).",
        "tip": "Cloud = thuê tài nguyên qua mạng, dùng bao nhiêu trả bấy nhiêu.",
        "points": [
            "Tài nguyên: compute, storage, network, software",
            "Truy cập qua Internet",
            "On-demand (theo yêu cầu)",
            "Pay-as-you-go",
        ],
    },
    {
        "id": 102,
        "title": "5 đặc tính NIST",
        "key": "On-demand self-service, Broad network access, Resource pooling, Rapid elasticity, Measured service.",
        "tip": "Nhớ: On Broad Resource Rapid Measured (OBRRM).",
        "points": [
            "On-demand self-service – tự phục vụ theo nhu cầu",
            "Broad network access – truy cập mạng rộng",
            "Resource pooling – gộp chung tài nguyên",
            "Rapid elasticity – co giãn nhanh",
            "Measured service – đo lường & tính phí theo dùng",
        ],
    },
    {
        "id": 103,
        "title": "IaaS / PaaS / SaaS",
        "key": "IaaS = hạ tầng (VM, storage, network) – user quản lý OS+app. PaaS = nền tảng+runtime – user chỉ code. SaaS = phần mềm hoàn chỉnh dùng qua trình duyệt.",
        "tip": "Pizza: IaaS tự nướng · PaaS bột+lò sẵn · SaaS giao tận miệng.",
        "points": [
            "IaaS: EC2, Azure VM – tự cài OS, app",
            "PaaS: Elastic Beanstalk, Heroku – chỉ deploy code",
            "SaaS: Gmail, Office 365 – chỉ dùng",
        ],
    },
    {
        "id": 104,
        "title": "Public / Private / Hybrid / Community",
        "key": "Public = dùng chung, nhà cung cấp quản lý (rẻ, co giãn). Private = riêng 1 tổ chức (bảo mật cao, đắt). Hybrid = Public + Private. Community = chia sẻ nhóm tổ chức cùng mục tiêu.",
        "tip": "Public = chung cư · Private = nhà riêng · Hybrid = cả hai · Community = khu tập thể chuyên ngành.",
        "points": [
            "Public: AWS, Azure, GCP",
            "Private: on-prem / VPC riêng",
            "Hybrid: kết hợp",
            "Community: ngân hàng, chính phủ cùng dùng",
        ],
    },
    {
        "id": 105,
        "title": "Ảo hóa (Virtualization)",
        "key": "Tạo phiên bản ảo của tài nguyên vật lý (máy chủ, lưu trữ, mạng) để chạy nhiều hệ thống độc lập trên 1 phần cứng. Lợi ích: tiết kiệm chi phí, tận dụng tài nguyên, dễ quản lý, cô lập.",
        "tip": "1 máy vật lý → nhiều máy ảo.",
        "points": [
            "Chạy nhiều OS/app trên 1 hardware",
            "Tiết kiệm chi phí & điện",
            "Tận dụng CPU/RAM tốt hơn",
            "Cô lập (isolation)",
        ],
    },
    {
        "id": 106,
        "title": "Hypervisor Type 1 & Type 2",
        "key": "Type 1 (bare-metal): chạy trực tiếp trên phần cứng (ESXi, Hyper-V, Xen) – hiệu năng cao, dùng server. Type 2 (hosted): chạy trên OS host (VMware Workstation, VirtualBox) – tiện dev/test.",
        "tip": "Type 1 = không cần OS chủ · Type 2 = cần OS chủ.",
        "points": [
            "Type 1: ESXi, Hyper-V, Xen, KVM",
            "Type 2: VirtualBox, VMware Workstation",
            "Type 1 hiệu năng & bảo mật tốt hơn cho production",
        ],
    },
    {
        "id": 107,
        "title": "vMotion · Snapshot · HA · FT · DR",
        "key": "vMotion = di chuyển VM đang chạy giữa host (không downtime). Snapshot = chụp trạng thái VM tại 1 thời điểm. HA = tự khởi động lại VM trên host khác khi host chết. FT = 2 VM mirror realtime, zero downtime. DR = khôi phục sau thảm họa (thường multi-Region).",
        "tip": "vMotion = chuyển sống · HA = tự cứu · FT = nhân bản sống · DR = cứu sau thảm họa.",
        "points": [
            "vMotion: live migration",
            "Snapshot: rollback nhanh",
            "HA: restart trên host khác",
            "FT: continuous availability (lockstep)",
            "DR: backup/restore cross-site",
        ],
    },
    {
        "id": 108,
        "title": "Container vs VM",
        "key": "VM ảo hóa cả phần cứng + OS riêng → nặng hơn, cô lập mạnh. Container chia sẻ OS kernel host, đóng gói app+deps → nhẹ, khởi động nhanh, dens hơn. Container không thay thế hoàn toàn VM.",
        "tip": "VM = nhà riêng có sân · Container = phòng trong chung cư (chung kernel).",
        "points": [
            "VM: hypervisor + guest OS đầy đủ",
            "Container: Docker/containerd + shared kernel",
            "Container: nhanh, nhẹ, portable",
            "VM: cô lập mạnh hơn, chạy nhiều OS khác nhau",
        ],
    },
    {
        "id": 109,
        "title": "DAS · NAS · SAN",
        "key": "DAS = gắn trực tiếp vào server (local disk). NAS = lưu trữ file qua mạng (NFS/SMB), dễ chia sẻ. SAN = mạng lưu trữ block tốc độ cao (iSCSI/FC), cho database/VM.",
        "tip": "DAS = ổ trong máy · NAS = tủ file mạng · SAN = mạng đĩa block chuyên dụng.",
        "points": [
            "DAS: Direct Attached Storage",
            "NAS: Network Attached Storage (file-level)",
            "SAN: Storage Area Network (block-level)",
        ],
    },
    {
        "id": 110,
        "title": "RAID 0 / 1 / 5 / 10",
        "key": "RAID 0 = striping (nhanh, không an toàn). RAID 1 = mirroring (an toàn, tốn dung lượng). RAID 5 = striping + parity (≥3 đĩa, cân bằng). RAID 10 = 1+0 (≥4 đĩa, vừa nhanh vừa an toàn).",
        "tip": "0 = tốc độ · 1 = mirror · 5 = parity · 10 = tốt nhất cả hai.",
        "points": [
            "RAID 0: nhanh, mất 1 đĩa = mất data",
            "RAID 1: mirror, dung lượng /2",
            "RAID 5: parity, chịu mất 1 đĩa",
            "RAID 10: mirror + stripe, chịu mất nhiều hơn",
        ],
    },
    {
        "id": 111,
        "title": "AWS Region · AZ · Edge",
        "key": "Region = vùng địa lý (nhiều AZ). Availability Zone = datacenter độc lập trong Region. Edge Location = điểm cache CDN (CloudFront). HA → nhiều AZ · DR → nhiều Region.",
        "tip": "HA = multi-AZ · DR = multi-Region.",
        "points": [
            "Region: ví dụ ap-southeast-1",
            "AZ: 1a, 1b, 1c… trong Region",
            "Edge: CloudFront cache gần user",
            "HA vs DR: AZ vs Region",
        ],
    },
    {
        "id": 112,
        "title": "Dịch vụ AWS then chốt",
        "key": "EC2 = máy ảo (IaaS). S3 = object storage. EBS = block storage gắn EC2. VPC = mạng riêng ảo. IAM = quản lý user/role/quyền. Security Group = firewall stateful. Auto Scaling + Load Balancer + CloudWatch = co giãn + phân tải + giám sát.",
        "tip": "EC2 chạy · S3 lưu object · EBS ổ đĩa · VPC mạng · IAM quyền.",
        "points": [
            "EC2, S3, EBS, VPC, IAM, Security Group",
            "ASG + ALB/NLB + CloudWatch",
        ],
    },
    {
        "id": 113,
        "title": "CAP · Scale up/out · Best practices",
        "key": "CAP Theorem: Consistency – Availability – Partition tolerance (chỉ chọn được 2). Scale up = tăng tài nguyên 1 máy · Scale out = thêm máy. Best practices: multi-AZ, backup+test restore, least privilege, mã hóa at-rest & in-transit.",
        "tip": "Scale up = nâng cấp máy · Scale out = thêm máy.",
        "points": [
            "CAP: chỉ đạt 2/3",
            "Scale up (vertical) vs Scale out (horizontal)",
            "Multi-AZ, backup, least privilege, encryption",
        ],
    },
]

# 4 bước cho mỗi topic
GON_BLANKS = [
    # ---- 101 Cloud definition ----
    {"qid": 101, "group": 101, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Cloud Computing chủ yếu cung cấp tài nguyên qua đâu?",
     "correct": "Internet",
     "options": ["Internet", "USB", "LAN nội bộ thôi", "Đĩa cứng ngoài"],
     "explain": "Cloud = tài nguyên qua Internet."},
    {"qid": 101, "group": 101, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "Đặc điểm thanh toán điển hình của Cloud:",
     "correct": "Pay-as-you-go (dùng bao nhiêu trả bấy nhiêu)",
     "options": ["Pay-as-you-go (dùng bao nhiêu trả bấy nhiêu)", "Trả cố định năm", "Miễn phí hoàn toàn", "Chỉ trả khi mua server"],
     "explain": "Trả theo mức dùng."},
    {"qid": 101, "group": 101, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Cloud = thuê tài nguyên CNTT qua Internet, trả tiền theo mức ___.",
     "answers": ["dùng", "su dung", "pay as you go", "pay-as-you-go", "dung"],
     "explain": "Theo mức dùng."},
    {"qid": 101, "group": 101, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Định nghĩa Điện toán đám mây (Cloud Computing).",
     "explain": "Viết đủ: tài nguyên gì, qua đâu, theo yêu cầu, thanh toán thế nào."},

    # ---- 102 NIST ----
    {"qid": 102, "group": 102, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Theo NIST, Cloud có bao nhiêu đặc tính cốt lõi?",
     "correct": "5",
     "options": ["3", "4", "5", "7"],
     "explain": "Đúng 5 đặc tính NIST."},
    {"qid": 102, "group": 102, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "5 đặc tính NIST gồm:",
     "correct": "On-demand self-service, Broad network access, Resource pooling, Rapid elasticity, Measured service",
     "options": [
         "On-demand self-service, Broad network access, Resource pooling, Rapid elasticity, Measured service",
         "IaaS, PaaS, SaaS, FaaS, CaaS",
         "Public, Private, Hybrid, Community, Multi-cloud",
         "EC2, S3, RDS, Lambda, VPC",
     ],
     "explain": "Đúng 5 đặc tính chuẩn NIST."},
    {"qid": 102, "group": 102, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Đặc tính co giãn nhanh của Cloud theo NIST gọi là Rapid ___.",
     "answers": ["elasticity", "Elasticity"],
     "explain": "Rapid elasticity."},
    {"qid": 102, "group": 102, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Liệt kê và giải thích ngắn 5 đặc tính NIST của Cloud.",
     "explain": "Ghi đủ tên + ý chính từng đặc tính."},

    # ---- 103 IaaS PaaS SaaS ----
    {"qid": 103, "group": 103, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "EC2, Azure VM thuộc mô hình:",
     "correct": "IaaS",
     "options": ["IaaS", "PaaS", "SaaS", "FaaS"],
     "explain": "Máy ảo = IaaS."},
    {"qid": 103, "group": 103, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "Mẹo pizza: SaaS tương ứng với…",
     "correct": "Pizza giao tận nơi, chỉ việc ăn",
     "options": [
         "Pizza giao tận nơi, chỉ việc ăn",
         "Tự mua nguyên liệu nướng",
         "Bột sẵn + tự phủ topping",
         "Thuê lò nướng",
     ],
     "explain": "IaaS tự nướng – PaaS bột sẵn – SaaS giao tận nơi."},
    {"qid": 103, "group": 103, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Gmail, Office 365 là ví dụ của mô hình ___.",
     "answers": ["saas", "SaaS", "Software as a Service"],
     "explain": "SaaS."},
    {"qid": 103, "group": 103, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: So sánh IaaS, PaaS, SaaS (ai quản lý gì + ví dụ).",
     "explain": "Nêu rõ phần user quản lý và ví dụ từng loại."},

    # ---- 104 Deployment models ----
    {"qid": 104, "group": 104, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Cloud dùng chung, nhà cung cấp quản lý, rẻ và co giãn tốt là:",
     "correct": "Public Cloud",
     "options": ["Public Cloud", "Private Cloud", "Hybrid Cloud", "Community Cloud"],
     "explain": "Public = dùng chung."},
    {"qid": 104, "group": 104, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "Kết hợp Public + Private gọi là:",
     "correct": "Hybrid Cloud",
     "options": ["Hybrid Cloud", "Community Cloud", "Multi-tenant", "Bare-metal"],
     "explain": "Hybrid = kết hợp."},
    {"qid": 104, "group": 104, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Cloud riêng cho một tổ chức, bảo mật cao gọi là ___ Cloud.",
     "answers": ["private", "Private", "riêng"],
     "explain": "Private Cloud."},
    {"qid": 104, "group": 104, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Phân biệt Public, Private, Hybrid, Community Cloud.",
     "explain": "Nêu đặc điểm chính và khi nào dùng."},

    # ---- 105 Virtualization ----
    {"qid": 105, "group": 105, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Ảo hóa cho phép:",
     "correct": "Chạy nhiều hệ thống trên 1 phần cứng",
     "options": [
         "Chạy nhiều hệ thống trên 1 phần cứng",
         "Chỉ chạy 1 OS duy nhất",
         "Bỏ hết phần cứng",
         "Chỉ dùng cho mạng",
     ],
     "explain": "Nhiều VM trên 1 host."},
    {"qid": 105, "group": 105, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "Lợi ích chính của ảo hóa:",
     "correct": "Tiết kiệm chi phí, tận dụng tài nguyên, dễ quản lý, cô lập",
     "options": [
         "Tiết kiệm chi phí, tận dụng tài nguyên, dễ quản lý, cô lập",
         "Chỉ tăng tốc Internet",
         "Bỏ nhu cầu backup",
         "Loại bỏ hoàn toàn hypervisor",
     ],
     "explain": "4 lợi ích then chốt."},
    {"qid": 105, "group": 105, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Ảo hóa tạo phiên bản ___ của tài nguyên vật lý.",
     "answers": ["ảo", "ao", "virtual"],
     "explain": "Phiên bản ảo."},
    {"qid": 105, "group": 105, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Định nghĩa ảo hóa và nêu các lợi ích chính.",
     "explain": "Định nghĩa + 3–4 lợi ích."},

    # ---- 106 Hypervisor ----
    {"qid": 106, "group": 106, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Hypervisor Type 1 (bare-metal) chạy:",
     "correct": "Trực tiếp trên phần cứng",
     "options": ["Trực tiếp trên phần cứng", "Trên Windows/Linux host", "Trong trình duyệt", "Trên container"],
     "explain": "Type 1 = bare-metal."},
    {"qid": 106, "group": 106, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "VMware Workstation, VirtualBox thuộc:",
     "correct": "Type 2 (hosted)",
     "options": ["Type 2 (hosted)", "Type 1 (bare-metal)", "Container runtime", "Hardware RAID"],
     "explain": "Type 2 cần OS host."},
    {"qid": 106, "group": 106, "level": "hard", "type": "blank", "step": 3,
     "prompt": "ESXi, Hyper-V là ví dụ Hypervisor Type ___.",
     "answers": ["1", "type 1", "Type 1", "bare-metal", "bare metal"],
     "explain": "Type 1."},
    {"qid": 106, "group": 106, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: So sánh Hypervisor Type 1 và Type 2 (vị trí chạy, ví dụ, khi nào dùng).",
     "explain": "Type 1 vs Type 2 rõ ràng."},

    # ---- 107 vMotion HA FT DR ----
    {"qid": 107, "group": 107, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "vMotion dùng để:",
     "correct": "Di chuyển VM đang chạy giữa các host (không downtime)",
     "options": [
         "Di chuyển VM đang chạy giữa các host (không downtime)",
         "Xóa VM",
         "Chỉ backup đĩa",
         "Tạo container",
     ],
     "explain": "Live migration."},
    {"qid": 107, "group": 107, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "FT (Fault Tolerance) khác HA ở điểm:",
     "correct": "FT mirror realtime → zero downtime; HA restart trên host khác (có downtime ngắn)",
     "options": [
         "FT mirror realtime → zero downtime; HA restart trên host khác (có downtime ngắn)",
         "FT chậm hơn HA",
         "HA không cần shared storage",
         "FT chỉ dùng cho container",
     ],
     "explain": "FT = continuous · HA = restart."},
    {"qid": 107, "group": 107, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Khôi phục sau thảm họa (thường multi-Region) gọi là ___.",
     "answers": ["dr", "DR", "disaster recovery", "Disaster Recovery"],
     "explain": "Disaster Recovery."},
    {"qid": 107, "group": 107, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Giải thích vMotion, Snapshot, HA, FT, DR (mỗi cái 1–2 câu).",
     "explain": "Đủ 5 khái niệm."},

    # ---- 108 Container vs VM ----
    {"qid": 108, "group": 108, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Container so với VM:",
     "correct": "Nhẹ hơn, chia sẻ kernel OS host",
     "options": [
         "Nhẹ hơn, chia sẻ kernel OS host",
         "Nặng hơn vì có guest OS đầy đủ",
         "Không thể chạy nhiều app",
         "Chỉ chạy trên Windows",
     ],
     "explain": "Container chia sẻ kernel."},
    {"qid": 108, "group": 108, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "Điểm mạnh của VM so với Container:",
     "correct": "Cô lập mạnh hơn, chạy được nhiều OS khác nhau",
     "options": [
         "Cô lập mạnh hơn, chạy được nhiều OS khác nhau",
         "Luôn nhẹ hơn container",
         "Khởi động nhanh hơn container",
         "Không cần hypervisor",
     ],
     "explain": "VM cô lập mạnh, đa OS."},
    {"qid": 108, "group": 108, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Công nghệ đóng gói app + dependencies, chia sẻ kernel host là ___.",
     "answers": ["container", "containers", "docker", "Container"],
     "explain": "Container."},
    {"qid": 108, "group": 108, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: So sánh Container và VM (kiến trúc, ưu nhược, khi nào dùng).",
     "explain": "Nêu rõ shared kernel vs guest OS."},

    # ---- 109 DAS NAS SAN ----
    {"qid": 109, "group": 109, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Lưu trữ gắn trực tiếp vào server gọi là:",
     "correct": "DAS",
     "options": ["DAS", "NAS", "SAN", "S3"],
     "explain": "DAS = Direct Attached."},
    {"qid": 109, "group": 109, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "NAS chủ yếu cung cấp:",
     "correct": "File-level storage qua mạng (NFS/SMB)",
     "options": [
         "File-level storage qua mạng (NFS/SMB)",
         "Block storage tốc độ cao cho DB",
         "Chỉ ổ đĩa local",
         "Object storage giống S3",
     ],
     "explain": "NAS = file share."},
    {"qid": 109, "group": 109, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Mạng lưu trữ block tốc độ cao (iSCSI/FC) gọi là ___.",
     "answers": ["san", "SAN", "Storage Area Network"],
     "explain": "SAN."},
    {"qid": 109, "group": 109, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Phân biệt DAS, NAS, SAN (cách gắn, mức lưu trữ, use-case).",
     "explain": "Đủ 3 loại."},

    # ---- 110 RAID ----
    {"qid": 110, "group": 110, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "RAID 1 dùng kỹ thuật:",
     "correct": "Mirroring",
     "options": ["Mirroring", "Striping only", "Parity only", "Compression"],
     "explain": "RAID 1 = mirror."},
    {"qid": 110, "group": 110, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "RAID 5 cần tối thiểu bao nhiêu đĩa?",
     "correct": "3",
     "options": ["2", "3", "4", "5"],
     "explain": "RAID 5 ≥ 3 đĩa."},
    {"qid": 110, "group": 110, "level": "hard", "type": "blank", "step": 3,
     "prompt": "RAID vừa nhanh vừa an toàn (mirror + stripe, ≥4 đĩa) là RAID ___.",
     "answers": ["10", "1+0", "raid 10", "RAID 10"],
     "explain": "RAID 10."},
    {"qid": 110, "group": 110, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Giải thích ngắn RAID 0, 1, 5, 10 (cơ chế + ưu nhược).",
     "explain": "Đủ 4 mức RAID."},

    # ---- 111 Region AZ Edge ----
    {"qid": 111, "group": 111, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Để đạt High Availability trên AWS nên triển khai trên:",
     "correct": "Nhiều Availability Zone",
     "options": ["Nhiều Availability Zone", "Chỉ 1 AZ", "Chỉ Edge Location", "Chỉ 1 Region 1 AZ"],
     "explain": "HA → multi-AZ."},
    {"qid": 111, "group": 111, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "Disaster Recovery (DR) thường cần:",
     "correct": "Nhiều Region",
     "options": ["Nhiều Region", "Chỉ 1 AZ", "Chỉ Security Group", "Chỉ S3 Standard"],
     "explain": "DR → multi-Region."},
    {"qid": 111, "group": 111, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Điểm cache CDN của AWS (CloudFront) gọi là ___ Location.",
     "answers": ["edge", "Edge"],
     "explain": "Edge Location."},
    {"qid": 111, "group": 111, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Giải thích Region, AZ, Edge Location và phân biệt HA vs DR.",
     "explain": "HA = multi-AZ · DR = multi-Region."},

    # ---- 112 AWS services ----
    {"qid": 112, "group": 112, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "S3 là loại lưu trữ:",
     "correct": "Object storage",
     "options": ["Object storage", "Block storage gắn EC2", "File storage NFS", "Tape library"],
     "explain": "S3 = object."},
    {"qid": 112, "group": 112, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "Security Group trên AWS là:",
     "correct": "Firewall stateful cho instance",
     "options": [
         "Firewall stateful cho instance",
         "User đăng nhập",
         "Loại ổ đĩa",
         "Vùng địa lý",
     ],
     "explain": "SG = firewall stateful."},
    {"qid": 112, "group": 112, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Dịch vụ máy ảo (IaaS) của AWS là ___.",
     "answers": ["ec2", "EC2", "Amazon EC2"],
     "explain": "EC2."},
    {"qid": 112, "group": 112, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Nêu vai trò EC2, S3, EBS, VPC, IAM, Security Group, Auto Scaling, Load Balancer, CloudWatch.",
     "explain": "Mỗi dịch vụ 1 ý ngắn."},

    # ---- 113 CAP Scale Best practices ----
    {"qid": 113, "group": 113, "level": "easy", "type": "mcq", "step": 1,
     "prompt": "Scale out nghĩa là:",
     "correct": "Thêm máy (horizontal)",
     "options": ["Thêm máy (horizontal)", "Tăng CPU/RAM 1 máy", "Giảm số máy", "Chỉ tăng ổ đĩa"],
     "explain": "Scale out = horizontal."},
    {"qid": 113, "group": 113, "level": "medium", "type": "mcq", "step": 2,
     "prompt": "CAP Theorem nói rằng hệ phân tán chỉ chọn được:",
     "correct": "2 trong 3: Consistency, Availability, Partition tolerance",
     "options": [
         "2 trong 3: Consistency, Availability, Partition tolerance",
         "Cả 3 cùng lúc luôn",
         "Chỉ Consistency",
         "Chỉ Availability",
     ],
     "explain": "Chỉ đạt 2/3."},
    {"qid": 113, "group": 113, "level": "hard", "type": "blank", "step": 3,
     "prompt": "Nguyên tắc IAM cấp đúng quyền cần thiết gọi là least ___.",
     "answers": ["privilege", "Privilege", "quyền"],
     "explain": "Least privilege."},
    {"qid": 113, "group": 113, "level": "write", "type": "write", "step": 4,
     "prompt": "✍️ TỰ LUẬN: Giải thích CAP Theorem, Scale up vs Scale out, và 3–4 best practices khi thiết kế trên cloud.",
     "explain": "CAP + scale + multi-AZ / backup / least privilege / encryption."},
]


def get_gon_quiz_items(level=None):
    """Trả về list item quiz cho Ôn siêu gọn, đã sort theo topic rồi 4 bước."""
    tmap = {t["id"]: t for t in GON_TOPICS}
    items = []
    for b in GON_BLANKS:
        t = tmap.get(b["qid"])
        if not t:
            continue
        if level and b["level"] != level:
            continue
        item = {
            "qid": b["qid"],
            "group": b.get("group", b["qid"]),
            "step": b.get("step", 1),
            "section": "G",
            "question": t["title"],
            "prompt": b["prompt"],
            "level": b["level"],
            "type": b["type"],
            "explain": b.get("explain", ""),
            "key": t["key"],
            "tip": t.get("tip", ""),
            "points": t.get("points", []),
        }
        if b["type"] == "mcq":
            opts = list(b["options"])
            import random
            random.shuffle(opts)
            item["correct"] = b["correct"]
            item["options"] = opts
        elif b["type"] == "blank":
            item["answers"] = b["answers"]
            item["correct"] = b["answers"][0]
        else:  # write
            item["correct"] = t["key"]
            item["answers"] = []
        items.append(item)
    order = {"easy": 0, "medium": 1, "hard": 2, "write": 3}
    items.sort(key=lambda x: (x["qid"], order.get(x["level"], 9), x.get("step", 0)))
    return items
