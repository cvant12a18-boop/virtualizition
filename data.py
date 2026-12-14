# Dữ liệu ôn tập Các công nghệ ảo hóa - CTK46MMT
# Ý chính in đậm + giải thích ngắn + mẹo nhớ

QUESTIONS = [
    # ========== PHẦN A – ĐIỆN TOÁN ĐÁM MÂY ==========
    {
        "id": 1,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Điện toán đám mây là gì?",
        "key": "Cloud Computing = thuê tài nguyên CNTT qua Internet, dùng bao nhiêu trả bấy nhiêu.",
        "points": [
            "Tài nguyên: máy chủ, lưu trữ, CSDL, mạng, phần mềm… do nhà cung cấp (AWS, Azure, GCP) quản lý.",
            "Không cần mua & vận hành phần cứng riêng.",
            "5 đặc tính NIST: (1) On-demand self-service, (2) Broad network access, (3) Resource pooling, (4) Rapid elasticity, (5) Measured service (pay-as-you-go)."
        ],
        "tip": "Nhớ 5 đặc tính NIST – đây là định nghĩa chuẩn."
    },
    {
        "id": 2,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Ưu / nhược điểm của điện toán đám mây",
        "key": "Ưu: tiết kiệm CapEx→OpEx, co giãn, triển khai nhanh, sẵn sàng cao, truy cập mọi nơi. Nhược: phụ thuộc Internet & nhà cung cấp, bảo mật/quyền riêng tư, ít kiểm soát.",
        "points": [
            "Ưu: Tiết kiệm đầu tư ban đầu, co giãn linh hoạt, triển khai nhanh, độ sẵn sàng cao, truy cập mọi thiết bị, nhà cung cấp lo bảo trì.",
            "Nhược: Phụ thuộc Internet, vendor lock-in, dữ liệu ở bên thứ ba, chi phí có thể tăng nếu không kiểm soát, ít kiểm soát hạ tầng, quy định pháp lý về vị trí dữ liệu."
        ],
        "tip": "Ưu = linh hoạt + tiết kiệm; Nhược = phụ thuộc + rủi ro dữ liệu."
    },
    {
        "id": 3,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "So sánh Cloud và On-Premise",
        "key": "Cloud: chi phí thấp ban đầu (OpEx), triển khai nhanh, co giãn dễ, nhà cung cấp lo. On-Premise: CapEx cao, triển khai chậm, kiểm soát toàn quyền, không phụ thuộc Internet.",
        "points": [
            "Chi phí: Cloud thấp ban đầu / On-prem cao.",
            "Triển khai: Cloud phút-giờ / On-prem tuần-tháng.",
            "Co giãn: Cloud dễ / On-prem khó.",
            "Kiểm soát: Cloud chia sẻ / On-prem toàn quyền.",
            "Phù hợp: Cloud = startup, tải thay đổi; On-prem = dữ liệu nhạy cảm, tải ổn định."
        ],
        "tip": "Cloud = thuê; On-prem = tự mua & tự lo."
    },
    {
        "id": 4,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Các loại triển khai điện toán đám mây",
        "key": "3 loại chính: Public – Private – Hybrid (+ Community, Multi-cloud).",
        "points": [
            "Public: nhà cung cấp sở hữu, nhiều khách dùng chung.",
            "Private: dành riêng một tổ chức.",
            "Hybrid: kết hợp Public + Private.",
            "Community: nhóm tổ chức cùng mục tiêu (bệnh viện, ngân hàng).",
            "Multi-cloud: nhiều nhà cung cấp public để tránh phụ thuộc."
        ],
        "tip": "Public = chung cư; Private = nhà riêng; Hybrid = nhà riêng + thuê kho khi cần."
    },
    {
        "id": 5,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Phân biệt Public – Private – Hybrid",
        "key": "Public: chung, rẻ, co giãn tốt, kiểm soát thấp. Private: riêng, đắt, kiểm soát cao. Hybrid: cân bằng, cloud bursting.",
        "points": [
            "Sở hữu: Public = nhà cung cấp; Private = doanh nghiệp; Hybrid = cả hai.",
            "Chi phí: Public thấp; Private cao; Hybrid trung bình.",
            "Bảo mật: Private cao nhất; Public thấp hơn; Hybrid dữ liệu nhạy cảm để Private.",
            "Co giãn: Public rất tốt; Private hạn chế; Hybrid tốt (bursting)."
        ],
        "tip": "Mẹo: Public = thuê chung cư; Private = nhà riêng; Hybrid = ở nhà nhưng thuê kho khi cần."
    },
    {
        "id": 6,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Phân biệt IaaS – PaaS – SaaS",
        "key": "IaaS = hạ tầng (máy ảo); PaaS = nền tảng dev; SaaS = phần mềm hoàn chỉnh. Càng lên SaaS khách càng ít quản lý.",
        "points": [
            "IaaS: thuê VM, lưu trữ, mạng → khách quản lý HĐH + app. Ví dụ: EC2, Azure VM.",
            "PaaS: runtime, DB sẵn → lập trình viên chỉ viết code. Ví dụ: Elastic Beanstalk, App Engine, Heroku.",
            "SaaS: phần mềm qua web, chỉ dùng. Ví dụ: Gmail, M365, Zoom, Salesforce."
        ],
        "tip": "Pizza: IaaS = tự mua nguyên liệu nướng; PaaS = bột sẵn + topping; SaaS = pizza giao tận nơi."
    },
    {
        "id": 7,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Một số nhà cung cấp và dịch vụ tiêu biểu",
        "key": "AWS (EC2, S3, RDS, Lambda), Azure (VM, Blob, Azure SQL), GCP (Compute Engine, BigQuery, GKE), Việt Nam: Viettel/FPT/VNG/VNPT Cloud.",
        "points": [
            "AWS: EC2, S3, RDS, Lambda, VPC.",
            "Azure: Virtual Machines, Blob Storage, Azure SQL, Azure AD, Functions.",
            "GCP: Compute Engine, Cloud Storage, BigQuery, GKE, App Engine.",
            "VN: Viettel Cloud, FPT Cloud, VNG Cloud, VNPT Cloud."
        ],
        "tip": "AWS lớn nhất; nhớ 3 dịch vụ cốt lõi mỗi nhà."
    },
    {
        "id": 8,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Dịch vụ IaaS",
        "key": "IaaS = thuê hạ tầng ảo hóa (máy chủ ảo, lưu trữ, mạng) – khách tự cài HĐH và ứng dụng.",
        "points": [
            "Linh hoạt & kiểm soát cao nhất, nhưng phải tự quản lý HĐH, vá lỗi, bảo mật.",
            "Nhà cung cấp: AWS, Azure, GCP, DigitalOcean, Alibaba, Viettel IDC.",
            "Dịch vụ phổ biến: EC2, Azure VM, Compute Engine, EBS/S3, VPC."
        ],
        "tip": "IaaS = bạn tự lo từ HĐH trở lên."
    },
    {
        "id": 9,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Dịch vụ PaaS",
        "key": "PaaS = nền tảng sẵn (HĐH, runtime, DB) để lập trình viên chỉ tập trung viết code và triển khai.",
        "points": [
            "Không cần quản lý server; tự động co giãn, cập nhật.",
            "Nhà cung cấp: AWS, Azure, GCP, Heroku, OpenShift.",
            "Ví dụ: Elastic Beanstalk, Azure App Service, Google App Engine, Heroku, RDS."
        ],
        "tip": "PaaS = chỉ viết code, cloud lo phần còn lại."
    },
    {
        "id": 10,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Dịch vụ SaaS",
        "key": "SaaS = phần mềm hoàn chỉnh chạy trên cloud, truy cập qua trình duyệt/app, trả phí thuê bao.",
        "points": [
            "Không cài đặt, không bảo trì; nhà cung cấp lo tất cả.",
            "Ví dụ: Gmail, Google Drive, Microsoft 365, Zoom, Dropbox, Salesforce, Slack, Canva, Netflix."
        ],
        "tip": "SaaS = chỉ việc dùng, không lo gì cả."
    },
    {
        "id": 11,
        "section": "A",
        "section_name": "Điện toán đám mây",
        "question": "Đối tượng sử dụng điện toán đám mây",
        "key": "Cá nhân, startup, doanh nghiệp lớn, lập trình viên, chính phủ, giáo dục, y tế, tài chính, e-commerce, game…",
        "points": [
            "Cá nhân: Drive, iCloud, email.",
            "Startup/SME: ít vốn, triển khai nhanh.",
            "Doanh nghiệp lớn: ERP/CRM, phân tích, mở rộng toàn cầu.",
            "Dev: môi trường dev/test, CI/CD.",
            "Chính phủ, giáo dục, y tế, ngân hàng, game…"
        ],
        "tip": "Gần như mọi đối tượng đều dùng được, tùy nhu cầu."
    },

    # ========== PHẦN B – ẢO HÓA & HẠ TẦNG ==========
    {
        "id": 12,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Ảo hóa là gì? Các loại ảo hóa",
        "key": "Ảo hóa = tạo phiên bản “ảo” của tài nguyên vật lý để một phần cứng chạy nhiều môi trường độc lập.",
        "points": [
            "Lợi ích: tận dụng phần cứng, tiết kiệm chi phí/điện, dễ quản lý, sao lưu, mở rộng.",
            "Loại: Server (VM), Desktop/VDI, Network (SDN/NSX), Storage (SAN/vSAN), Application, Container (Docker)."
        ],
        "tip": "Ảo hóa = 1 phần cứng → nhiều môi trường độc lập."
    },
    {
        "id": 13,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Ảo hóa máy chủ là gì?",
        "key": "Chia một máy chủ vật lý thành nhiều máy chủ ảo (VM) độc lập nhờ Hypervisor.",
        "points": [
            "Mỗi VM có CPU/RAM/đĩa/mạng ảo + HĐH riêng, cô lập với nhau.",
            "Trước: 1 server = 1 app (tận dụng 10–15%). Sau: nhiều VM → tận dụng 60–80%.",
            "Lợi ích: giảm chi phí, triển khai nhanh, dễ sao lưu/di chuyển, hỗ trợ HA/DR."
        ],
        "tip": "Server ảo hóa = nhiều VM trên 1 máy vật lý."
    },
    {
        "id": 14,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Hypervisor – Type 1 và Type 2",
        "key": "Hypervisor = phần mềm tạo & quản lý VM. Type 1 (Bare-metal) cài trực tiếp lên phần cứng; Type 2 chạy trên HĐH host.",
        "points": [
            "Type 1: hiệu năng cao, ổn định, dùng Production (ESXi, Hyper-V Server, XenServer, KVM).",
            "Type 2: hiệu năng thấp hơn, dùng học tập/test (Workstation, VirtualBox, Fusion).",
            "Type 1 ít lớp trung gian → nhanh & an toàn hơn."
        ],
        "tip": "Type 1 = bare-metal (production); Type 2 = hosted (học/test)."
    },
    {
        "id": 15,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Các loại card mạng trên VMware Workstation",
        "key": "Bridged (như máy thật trong LAN), NAT (ra Internet nhưng bị giấu), Host-only (chỉ với host), LAN Segment (chỉ giữa VM).",
        "points": [
            "Bridged (VMnet0): VM như máy riêng trong LAN, nhận IP cùng dải.",
            "NAT (VMnet8): ra Internet, máy ngoài không thấy VM – phổ biến nhất.",
            "Host-only (VMnet1): chỉ host ↔ VM, không ra ngoài.",
            "LAN Segment: chỉ các VM với nhau, không có host."
        ],
        "tip": "Bridged = cầu nối LAN; NAT = giấu sau host; Host-only = chỉ nói với host."
    },
    {
        "id": 16,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Các loại card mạng trên Hyper-V (Virtual Switch)",
        "key": "External = ra ngoài tất cả; Internal = VM + Host; Private = chỉ VM với nhau.",
        "points": [
            "External: gắn card vật lý → VM ↔ ngoài, host, VM khác.",
            "Internal: không gắn card vật lý → VM ↔ Host, không ra ngoài.",
            "Private: chỉ VM với nhau, không qua host."
        ],
        "tip": "External = tất cả; Internal = VM+Host; Private = chỉ VM."
    },
    {
        "id": 17,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Lý do VMware Workstation không dùng ảo hóa máy chủ ở Production",
        "key": "Workstation là Type 2 → hiệu năng thấp, phụ thuộc HĐH host, thiếu HA/vMotion/DRS, mở rộng kém, bảo mật thấp hơn.",
        "points": [
            "Hiệu năng thấp (qua HĐH host).",
            "Host lỗi → toàn bộ VM sập.",
            "Thiếu tính năng doanh nghiệp (HA, vMotion, DRS, FT, vCenter).",
            "Khó mở rộng, quản lý quy mô lớn.",
            "→ Production dùng Type 1: ESXi hoặc Hyper-V."
        ],
        "tip": "Type 2 chỉ để học/test, không phải production."
    },
    {
        "id": 18,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Phân biệt NAS – SAN – DAS",
        "key": "DAS = ổ gắn thẳng 1 máy; NAS = ổ mạng chia sẻ file (file-level); SAN = mạng lưu trữ chuyên dụng, block-level, hiệu năng cao.",
        "points": [
            "DAS: Direct Attached, gắn trực tiếp, block, 1 máy.",
            "NAS: Network Attached, LAN/IP, file-level (SMB/NFS), nhiều người chia sẻ file.",
            "SAN: Storage Area Network, Fibre Channel/iSCSI, block-level, nhiều server, dùng datacenter/ảo hóa."
        ],
        "tip": "DAS = ổ thẳng máy; NAS = ổ mạng file; SAN = mạng lưu trữ block."
    },
    {
        "id": 19,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Thin disk và Thick disk",
        "key": "Thin = dùng bao nhiêu cấp bấy nhiêu (tiết kiệm, rủi ro over-provision). Thick = cấp đủ ngay (an toàn, hiệu năng tốt).",
        "points": [
            "Thin: file tăng dần, tiết kiệm dung lượng, hiệu năng hơi thấp hơn.",
            "Thick: cấp đủ từ đầu, ổn định, an toàn.",
            "Thick Lazy Zeroed vs Eager Zeroed (Eager tốt nhất, dùng FT).",
            "Ví dụ 100GB: Thin ~20GB nếu mới dùng 20GB; Thick = 100GB."
        ],
        "tip": "Thin = tiết kiệm; Thick = an toàn + nhanh (production)."
    },
    {
        "id": 20,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Snapshot / Checkpoint",
        "key": "Snapshot (VMware) / Checkpoint (Hyper-V) = ảnh chụp trạng thái VM tại một thời điểm để quay lại (revert).",
        "points": [
            "Lưu trạng thái đĩa, cấu hình, (tùy chọn) RAM.",
            "Dùng trước khi cập nhật/cài phần mềm/thử nghiệm.",
            "Không phải backup; giữ lâu làm chậm VM → xóa sau khi dùng xong."
        ],
        "tip": "Snapshot = chụp ảnh để revert, không phải sao lưu."
    },
    {
        "id": 21,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "iSCSI là gì?",
        "key": "iSCSI = giao thức đưa lệnh SCSI qua mạng IP/Ethernet → server dùng ổ đĩa từ xa như ổ cục bộ (block storage).",
        "points": [
            "Initiator = máy khách; Target = storage. Cổng TCP 3260, định danh IQN.",
            "Cách xây SAN rẻ bằng Ethernet thay Fibre Channel.",
            "Dùng trong ảo hóa để nhiều host chia sẻ datastore (vMotion, HA)."
        ],
        "tip": "iSCSI = SCSI qua IP → SAN rẻ."
    },
    {
        "id": 22,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "Live Migration (vMotion)",
        "key": "Live Migration = di chuyển VM đang chạy sang host khác gần như không downtime.",
        "points": [
            "Chép RAM + trạng thái sang host mới rồi chuyển quyền điều khiển.",
            "Yêu cầu: shared storage (SAN/NAS) + mạng chuyên dụng.",
            "Dùng: bảo trì host, cân bằng tải (DRS), tránh host sắp hỏng.",
            "VMware = vMotion; Hyper-V = Live Migration."
        ],
        "tip": "vMotion = chuyển nhà có kế hoạch, không dừng dịch vụ."
    },
    {
        "id": 23,
        "section": "B",
        "section_name": "Ảo hóa & Hạ tầng",
        "question": "RAID và so sánh RAID 0, 1, 5, 10",
        "key": "RAID = ghép nhiều ổ thành khối logic tăng tốc và/hoặc an toàn. RAID 0 nhanh không an toàn; RAID 1 mirror; RAID 5 stripe+parity; RAID 10 nhanh+an toàn.",
        "points": [
            "RAID 0: Striping, N ổ 100%, không chịu lỗi, rất nhanh.",
            "RAID 1: Mirroring, N/2, chịu 1 ổ, tốt cho dữ liệu quan trọng.",
            "RAID 5: Stripe + parity, N-1, chịu 1 ổ, cân bằng.",
            "RAID 10: Mirror rồi stripe, N/2, chịu 1 ổ mỗi cặp, nhanh + an toàn (CSDL)."
        ],
        "tip": "0 = nhanh không an toàn; 1 = gương; 5 = cân bằng; 10 = nhanh + an toàn."
    },

    # ========== PHẦN C – AWS ==========
    {
        "id": 24,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "AWS là gì? Một số dịch vụ phổ biến",
        "key": "AWS = nền tảng cloud của Amazon, >200 dịch vụ, trả theo mức dùng. Cốt lõi: EC2, S3, RDS, VPC, IAM, Lambda…",
        "points": [
            "Compute: EC2, Lambda, Beanstalk, ECS/EKS.",
            "Storage: S3, EBS, EFS, Glacier.",
            "Database: RDS, DynamoDB, Aurora, Redshift.",
            "Networking: VPC, Route 53, CloudFront, ELB.",
            "Security: IAM, KMS, Security Group."
        ],
        "tip": "Nhớ nhóm: Compute – Storage – DB – Network – Security."
    },
    {
        "id": 25,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "AWS Region và Availability Zone",
        "key": "Region = khu vực địa lý độc lập. AZ = 1 hoặc nhiều datacenter độc lập trong Region (thường ≥3 AZ).",
        "points": [
            "Region độc lập, dữ liệu không tự rời Region; chọn theo độ trễ, pháp lý, giá, dịch vụ.",
            "AZ cách nhau vài chục km, nguồn điện/mạng riêng, nối bằng đường truyền tốc độ cao.",
            "Triển khai nhiều AZ → tính sẵn sàng cao."
        ],
        "tip": "Region = thành phố; AZ = các tòa datacenter trong thành phố."
    },
    {
        "id": 26,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "AWS Edge Location",
        "key": "Edge Location = điểm hiện diện (PoP) gần người dùng cuối, dùng cache nội dung giảm độ trễ (CloudFront, Route 53…).",
        "points": [
            "Dùng bởi CloudFront (CDN), Route 53, Global Accelerator.",
            "Nội dung phổ biến được cache → tải nhanh từ điểm gần nhất.",
            "Số lượng Edge Location nhiều hơn rất nhiều so với Region."
        ],
        "tip": "Edge = gần người dùng, cache để nhanh."
    },
    {
        "id": 27,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "AWS EC2",
        "key": "EC2 = thuê máy chủ ảo (instance) – dịch vụ IaaS cốt lõi của AWS.",
        "points": [
            "AMI = image tạo instance; Instance type = cấu hình CPU/RAM.",
            "Lưu trữ: EBS (bền vững) hoặc Instance Store (tạm).",
            "Bảo mật: Security Group, Key Pair.",
            "Giá: On-Demand, Reserved/Savings Plans, Spot (rẻ nhất, có thể bị thu hồi)."
        ],
        "tip": "EC2 = máy ảo AWS; nhớ AMI + Security Group + các mô hình giá."
    },
    {
        "id": 28,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "AWS S3",
        "key": "S3 = lưu trữ đối tượng (object storage), dung lượng gần như không giới hạn, độ bền 11 số 9.",
        "points": [
            "Object (file + metadata) trong Bucket (tên duy nhất toàn cầu). Object tối đa 5 TB.",
            "Tính năng: Versioning, mã hóa, Lifecycle, hosting website tĩnh, replication.",
            "Dùng: backup, file/ảnh/video, data lake, web tĩnh."
        ],
        "tip": "S3 = object storage, bucket + object, 11 nines."
    },
    {
        "id": 29,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "Các dịch vụ lưu trữ trên AWS",
        "key": "S3 (object), EBS (block gắn EC2), EFS (file NFS chia sẻ), Glacier (lưu trữ lạnh), FSx, Storage Gateway, Snowball…",
        "points": [
            "S3 = object; EBS = block (ổ cứng EC2); EFS = file chia sẻ nhiều EC2.",
            "Glacier = archive rẻ; Storage Gateway = hybrid; Snowball = chuyển dữ liệu lớn vật lý."
        ],
        "tip": "S3 object – EBS block – EFS file – Glacier lạnh."
    },
    {
        "id": 30,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "AWS Database",
        "key": "RDS (SQL quản lý: MySQL, PostgreSQL… + Multi-AZ), Aurora (hiệu năng cao), DynamoDB (NoSQL), Redshift (warehouse), ElastiCache…",
        "points": [
            "RDS: CSDL quan hệ được quản lý, Multi-AZ, Read Replica.",
            "Aurora: tương thích MySQL/PostgreSQL, hiệu năng cao.",
            "DynamoDB: NoSQL key-value, serverless, tự co giãn.",
            "Redshift: data warehouse phân tích lớn."
        ],
        "tip": "RDS = SQL quản lý; DynamoDB = NoSQL; Redshift = warehouse."
    },
    {
        "id": 31,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "AWS Load Balancer (ELB)",
        "key": "ELB = tự động phân phối lưu lượng đến nhiều đích ở nhiều AZ → tăng sẵn sàng & chịu tải. Health check + thường kết hợp Auto Scaling.",
        "points": [
            "ALB (tầng 7 HTTP/HTTPS, định tuyến URL), NLB (tầng 4 TCP/UDP, hiệu năng cao), GWLB, CLB (cũ).",
            "Health check: chỉ gửi traffic đến đích còn sống.",
            "Kết hợp Auto Scaling: tải tăng → thêm EC2."
        ],
        "tip": "ELB = cân bằng tải + health check + Multi-AZ."
    },
    {
        "id": 32,
        "section": "C",
        "section_name": "Amazon Web Services",
        "question": "So sánh AWS và triển khai truyền thống (On-premises)",
        "key": "On-prem Server ↔ EC2; DAS/SAN ↔ EBS; NAS ↔ EFS; RDBMS ↔ RDS; Firewall ↔ Security Group/NACL; Admin ↔ IAM.",
        "points": [
            "Compute: Server vật lý → EC2 (từ AMI).",
            "Storage: DAS/SAN → EBS; NAS → EFS; Object → S3.",
            "DB: RDBMS → RDS.",
            "Security: Firewall/ACL → Security Group, NACL, IAM.",
            "AWS: trả theo dùng, triển khai phút, co giãn tự động; On-prem: đầu tư lớn, tự lo toàn bộ."
        ],
        "tip": "Map từng thành phần on-prem sang dịch vụ AWS tương ứng."
    },

    # ========== PHẦN D – NÂNG CAO ==========
    {
        "id": 33,
        "section": "D",
        "section_name": "Nâng cao",
        "question": "So sánh vMotion, HA và Fault Tolerance (FT)",
        "key": "vMotion = di chuyển có kế hoạch, downtime ≈0. HA = restart VM khi host chết (có downtime vài phút). FT = bản sao chạy song song, downtime =0.",
        "points": [
            "vMotion: bảo trì/cân bằng tải, chép RAM, shared storage.",
            "HA: sự cố không báo trước, phát hiện host chết → restart VM.",
            "FT: ứng dụng cực quan trọng, secondary VM đồng bộ, tốn gấp đôi tài nguyên."
        ],
        "tip": "vMotion = chuyển nhà kế hoạch; HA = nhà cháy dựng lại; FT = nhà dự phòng chạy sẵn."
    },
    {
        "id": 34,
        "section": "D",
        "section_name": "Nâng cao",
        "question": "Điện toán phi máy chủ (Serverless Computing)",
        "key": "Serverless = chỉ viết & chạy code, không quản lý server; cloud tự cấp phát, co giãn, tính tiền theo thực thi (có thể về 0).",
        "points": [
            "“Không máy chủ” = khách không quản lý server (server vẫn tồn tại).",
            "Event-driven, auto-scale (kể cả 0), pay-per-execution.",
            "Ví dụ: AWS Lambda, Azure Functions, Google Cloud Functions + API Gateway, DynamoDB, Fargate.",
            "Hạn chế: cold start, giới hạn thời gian chạy, phụ thuộc nhà cung cấp."
        ],
        "tip": "Serverless = viết hàm, cloud lo server, trả theo lần chạy."
    },
    {
        "id": 35,
        "section": "D",
        "section_name": "Nâng cao",
        "question": "S3 Storage Classes: Standard, Intelligent-Tiering, Glacier",
        "key": "Standard = truy cập thường xuyên (đắt, nhanh). Intelligent-Tiering = tự tối ưu theo thói quen. Glacier = archive rẻ, lấy chậm.",
        "points": [
            "Standard: mili giây, chi phí lưu trữ cao nhất.",
            "Intelligent-Tiering: tự chuyển tầng, phí giám sát nhỏ.",
            "Glacier: rẻ nhất, restore vài phút–vài giờ (Instant/Flexible/Deep Archive)."
        ],
        "tip": "Standard = nóng; Intelligent = tự tối ưu; Glacier = đông lạnh."
    },
    {
        "id": 36,
        "section": "D",
        "section_name": "Nâng cao",
        "question": "AWS Well-Architected Framework",
        "key": "6 trụ cột: Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, Sustainability.",
        "points": [
            "1. Operational Excellence – tự động hóa, giám sát, cải tiến.",
            "2. Security – IAM, mã hóa, đặc quyền tối thiểu.",
            "3. Reliability – Multi-AZ, Auto Scaling, tự phục hồi.",
            "4. Performance Efficiency – chọn đúng tài nguyên, co giãn.",
            "5. Cost Optimization – chỉ trả cái cần (Reserved, Spot…).",
            "6. Sustainability – giảm tác động môi trường."
        ],
        "tip": "Vận – Bảo – Tin – Hiệu – Chi – Bền."
    },
    {
        "id": 37,
        "section": "D",
        "section_name": "Nâng cao",
        "question": "Vai trò của AWS IAM",
        "key": "IAM = quản lý ai được truy cập tài nguyên nào và làm gì. User / Group / Role / Policy. Nguyên tắc Least Privilege.",
        "points": [
            "User = danh tính người/ứng dụng; Group = tập hợp User; Role = quyền tạm thời (assume); Policy = JSON định nghĩa quyền.",
            "Least Privilege: chỉ cấp đúng & đủ quyền → giảm thiệt hại khi bị lộ/hack.",
            "Thực hành: không dùng root hằng ngày, bật MFA, dùng Role, rà soát quyền định kỳ."
        ],
        "tip": "User=người; Group=nhóm; Role=mũ mượn tạm; Policy=bản quy định. Least Privilege rất quan trọng."
    },
    {
        "id": 38,
        "section": "D",
        "section_name": "Nâng cao",
        "question": "High Availability (HA) và Disaster Recovery (DR)",
        "key": "HA = giảm downtime sự cố nhỏ (nhiều AZ trong 1 Region). DR = khôi phục sau thảm họa lớn (khác Region). RTO/RPO cho DR.",
        "points": [
            "HA: redundancy, Multi-AZ, ELB, Auto Scaling → uptime cao.",
            "DR: backup, replication, site dự phòng; chiến lược: Backup&Restore → Pilot Light → Warm Standby → Multi-site Active/Active.",
            "HA không thay thế DR (HA không cứu được khi sập cả Region).",
            "HA = nhiều AZ; DR = nhiều Region."
        ],
        "tip": "HA = nhiều AZ (cùng thành phố); DR = nhiều Region (khác thành phố)."
    },
]

SECTIONS = {
    "A": {"name": "Điện toán đám mây", "range": "1–11", "color": "#2563eb"},
    "B": {"name": "Ảo hóa & Hạ tầng", "range": "12–23", "color": "#059669"},
    "C": {"name": "Amazon Web Services", "range": "24–32", "color": "#d97706"},
    "D": {"name": "Nâng cao", "range": "33–38", "color": "#7c3aed"},
}
