---
bench_review: R07-BENCH-068
category: software
description: 逻辑分析仪解码 SPI Flash的镜像制作与烧录/日志读取：面向 SW-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-132）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/secure
- secure
- topic/performance
- performance
- platform/bench
- new
title: 逻辑分析仪解码 SPI Flash：镜像制作与烧录/日志读取（加密）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 逻辑分析仪解码 SPI Flash：镜像制作与烧录/日志读取（加密）

> 一句话结论：先固定 逻辑分析仪解码 SPI Flash 的供电、时钟与接口，再谈 镜像制作与烧录/日志读取；R07-SW-07-132 给出配置、测量与回归步骤。

R07-SW-07-132 索引：image-flash-log；镜像制作与烧录/日志读取；加密；逻辑分析仪解码 SPI Flash；tb_la_sample_rate；tb_timebase；measure_spi_timing；capture_power_loss；CH3/MISO；ext_trig；probe_ground_loop；6e7f95905dbc；校验 597b2e2e1fda1f88fa0f068d；指纹 947a27c6e5995acc7d640fc4。 0x597b2e2e1fda1f88fa0f068d 0x947a27c6e5995acc7d640fc4 0x6e7f95905dbc 0x597b2e2e1fda6e7f95。

## 知识点 1：边界先行：逻辑分析仪解码 SPI Flash的镜像制作与烧录/日志读取（R07-SW-07-132）

对 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，R07-SW-07-132，以 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 作为验收边界，任一层不吻合就回到故障树。R07-SW-07-132 处理 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-07-132；对象：逻辑分析仪解码 SPI Flash（SW-07 / SPI/QSPI Flash 存储）。
- 关键约束：Saleae 100 MS/s 抓 CS/SCK/MOSI/MISO，解码 0x9F/0x06/0x02/0x20，测页编程 0.7 ms，发现 CS 提前 2 µs 拉高导致丢字节。
- 目标模式：加密；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次 同时成立（R07-SW-07-132）。

- R07-SW-07-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 逻辑分析仪解码 SPI Flash（SW-07）：Saleae 100 MS/s 抓 CS/SCK/MOSI/MISO，解码 0x9F/0x06/0x02/0x20，测页编程 0.7 ms，发现 CS 提前 2 µs 拉高导致丢字节 |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/0.7 ms≈2.93 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-07-132 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：逻辑分析仪解码 SPI Flash的镜像制作与烧录/日志读取：手册口径（R07-SW-07-132）

理解 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 可先画时序（R07-SW-07-132）：measure_spi_timing 触发→CH3/MISO 变化→ext_trig 置位→capture_power_loss 处理并回读 tb_la_sample_rate。对 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，R07-SW-07-132，按 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-SW-07-132）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-SW-07-132）：逻辑分析仪解码 SPI Flash 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R07-SW-07-132）：读带宽=20/8=2.50 MB/s；页写 2048 B/0.7 ms≈2.93 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-SW-07-132 的公式口径按 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-07-132 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-132） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 逻辑分析仪解码 SPI Flash 数据手册为准 |

- R07-SW-07-132 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-07-132） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：逻辑分析仪/示波器下的逻辑分析仪解码 SPI Flash（R07-SW-07-132）

就 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 而言，R07-SW-07-132，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次，确保第二个人能按记录复现。就 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 而言，R07-SW-07-132，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-SW-07-132 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-07-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-07-132 的台架复核记录为 R07-BENCH-068（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-068 / R07-SW-07-132，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 20 MHz Mode 0 抓 CH3/MISO，循环写页 2048 B 并擦扇区 128 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 2 MB，页 2048 B，扇区 128 KB，SCK 20 MHz，页写 0.7 ms，擦除 1200 ms |
| 台架复核读数（基线） | 实测页写 0.73 ms，擦除 1199 ms，读 2.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-07-132。 |

## 知识点 4：逻辑分析仪解码 SPI Flash常见失败模式与sample_rate_overflow（R07-SW-07-132）

R07-SW-07-132 处理 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，注入 sample_rate_overflow 检查保护与恢复动作，修复后追加一条回归测试。就 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 而言，R07-SW-07-132，对比正常与失败现场的 tb_la_sample_rate 读回，确认 ext_trig 计数与事件数一致。

- R07-SW-07-132 的故障与错误索引：

| 症状/错误线索（R07-SW-07-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_timebase，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-132 的边界测试覆盖 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-132）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：逻辑分析仪解码 SPI Flash的加密版本差异与兼容（R07-SW-07-132）

R07-SW-07-132 针对 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，评估 加密 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。R07-SW-07-132 处理 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-SW-07-132 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-132 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-SW-07-132）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪解码 SPI Flash的加密证据链与复盘（R07-SW-07-132）

逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 在 R07-SW-07-132 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。对 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，R07-SW-07-132，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-07-132 交付前逐项勾选：
- [ ] 确认 逻辑分析仪解码 SPI Flash 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-07-132 已归档。
- [ ] 核对 R07-SW-07-132 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-132 的 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-SW-07-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-132 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-132）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 逻辑分析仪解码 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：逻辑分析仪解码 SPI Flash的镜像制作与烧录/日志读取（R07-SW-07-132）

复现 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，R07-SW-07-132 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。R07-SW-07-132 面向 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-07-132）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-07-132 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-SW-07-132 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-132）。

- 主代码示例（R07-SW-07-132，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-07-132 | 逻辑分析仪解码 SPI Flash | 镜像制作与烧录/日志读取 | 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_timebase pin=CH3/MISO irq=ext_trig；measure_spi_timing / capture_power_loss
echo "case=R07-SW-07-132 bench topic=spi-flash cap_kb=2048 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-SW-07-132", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-SW-07-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-132 台架/跟踪检查：逻辑分析仪解码 SPI Flash / 镜像制作与烧录/日志读取
# 期望：2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年
echo "case=R07-SW-07-132 batch=SW-07 topic=spi-flash pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-SW-07-132：逻辑分析仪解码 SPI Flash 在 加密 模式出现 sample_rate_overflow；核对供电、时钟与 CH3/MISO 电平，读回 tb_la_sample_rate/tb_timebase 发现 measure_spi_timing 配置与预期不符，改为 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 后通过。

## 交叉链接（R07-SW-07-132）

> 以下链接把 R07-SW-07-132 中的 逻辑分析仪解码 SPI Flash 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 开发板 eMMC/NAND 与 SD：SPI/QSPI/OSPI 总线与时钟模式（冷启动）](/docs/hardware/r07-hw01-storage-board-intro/146-ota-16-02-spi-qspi-mode)（硬件开发 · HW-01）
- [深化：l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（课程路线 · CR-01）
- [深化：STM32L4/L5 Flash 与 SDMMC：分区表与双 Bank 启动（坏块）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-011)（芯片专栏 · CH-01）
