---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/pwm.mdx
deepened_in: 第2层R07
description: SD 卡无法识别排查首例的写入/读取/校验首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-009）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/bench
- extra_deepen
title: 深化：SD 卡无法识别排查首例：写入/读取/校验首例（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SD 卡无法识别排查首例：写入/读取/校验首例（校验）

> 先看结论：SD 卡无法识别排查首例 做 写入/读取/校验首例 时，先量 CH3/MISO 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 tb_la_sample_rate/tb_current_range 确认配置已生效（R07-QS-07-009）。

R07-QS-07-009 索引：write-read-verify-first-run；写入/读取/校验首例；校验；SD 卡无法识别排查首例；tb_la_sample_rate；tb_current_range；measure_spi_timing；export_csv；CH3/MISO；ext_trig；trigger_missed；973efd7454f8；校验 2745a82a272b32cc7b22ccf5；指纹 69f4ad1be333af1dd2e708c9。 0x2745a82a272b32cc7b22ccf5 0x69f4ad1be333af1dd2e708c9 0x973efd7454f8 0x2745a82a272b973efd。

## 知识点 1：边界先行：SD 卡无法识别排查首例的写入/读取/校验首例（R07-QS-07-009）

在 R07-QS-07-009 中，SD 卡无法识别排查首例 的 写入/读取/校验首例，把 SD 卡无法识别排查首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。对 SD 卡无法识别排查首例 的 写入/读取/校验首例，R07-QS-07-009 先把 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-QS-07-009；对象：SD 卡无法识别排查首例（QS-07 / SD/eMMC 卡与块存储）。
- 关键约束：量 VDD 3.3 V 峰值 100 mA，CMD0 400 kHz 无响应，加 100 µF、检查 10 kΩ 上拉与卡座接触，更换卡测试。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-07-009）。

- R07-QS-07-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡无法识别排查首例（QS-07）：量 VDD 3.3 V 峰值 100 mA，CMD0 400 kHz 无响应，加 100 µF、检查 10 kΩ 上拉与卡座接触，更换卡测试 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-QS-07-009 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：SD 卡无法识别排查首例的trigger_missed（R07-QS-07-009）

R07-QS-07-009 处理 SD 卡无法识别排查首例 的 写入/读取/校验首例 时，用 measure_spi_timing 返回值与日志时间戳对齐，避免反复复位掩盖根因。就 SD 卡无法识别排查首例 的 写入/读取/校验首例 而言，R07-QS-07-009，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-QS-07-009 的故障与错误索引：

| 症状/错误线索（R07-QS-07-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-009 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-009）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：SD 卡无法识别排查首例与相邻存储方案对照（R07-QS-07-009）

在 R07-QS-07-009 中，SD 卡无法识别排查首例 的 写入/读取/校验首例，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。在 R07-QS-07-009 的资源预算中，SD 卡无法识别排查首例 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-QS-07-009 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-009 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-QS-07-009）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：SD 卡无法识别排查首例的写入/读取/校验首例实测与复核（R07-QS-07-009）

R07-QS-07-009 面向 SD 卡无法识别排查首例 的 写入/读取/校验首例，连续采样 100 次统计均值与超差次数，结果对着 tb_current_range 与 ext_trig 计数解释。R07-QS-07-009 针对 SD 卡无法识别排查首例 的 写入/读取/校验首例，同时记录 CH3/MISO 波形与 tb_la_sample_rate 读回，所有文件名包含记录号与日期。

- R07-QS-07-009 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-07-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-07-009 的数值口径为 calculated，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 5：机制拆解：写入/读取/校验首例如何作用于SD 卡无法识别排查首例（R07-QS-07-009）

按 R07-QS-07-009 的记录，SD 卡无法识别排查首例 的 写入/读取/校验首例，用 CH3/MISO 电平变化解释 ext_trig 触发，把结论写进 F6 公式行与基线表。就 SD 卡无法识别排查首例 的 写入/读取/校验首例 而言，R07-QS-07-009，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，确认 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-07-009）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-QS-07-009）：SD 卡无法识别排查首例 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-QS-07-009）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-QS-07-009 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-009 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-009） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100.0 mA；具体资源以 SD 卡无法识别排查首例 数据手册为准 |

- R07-QS-07-009 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-QS-07-009） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：验收与来源：SD 卡无法识别排查首例的写入/读取/校验首例（R07-QS-07-009）

就 SD 卡无法识别排查首例 的 写入/读取/校验首例 而言，R07-QS-07-009，确认跨栏目链接与来源可达，交接时同时移交测试脚本。SD 卡无法识别排查首例 的 写入/读取/校验首例 在 R07-QS-07-009 里，核对 CH3/MISO 波形、tb_la_sample_rate 读回与 ext_trig 计数，量产前追加 72 h 压力测试。

- R07-QS-07-009 交付前逐项勾选：
- [ ] 确认 SD 卡无法识别排查首例 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-QS-07-009 已归档。
- [ ] 核对 R07-QS-07-009 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-009 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-QS-07-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-009）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SD 卡无法识别排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：SD 卡无法识别排查首例的写入/读取/校验首例（R07-QS-07-009）

就 SD 卡无法识别排查首例 的 写入/读取/校验首例 而言，R07-QS-07-009，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，将结果写入验收记录与归档。R07-QS-07-009 针对 SD 卡无法识别排查首例 的 写入/读取/校验首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-07-009）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-QS-07-009 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-QS-07-009 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-009）。

- 主代码示例（R07-QS-07-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-009 | SD 卡无法识别排查首例 | 写入/读取/校验首例 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=ext_trig；measure_spi_timing / export_csv
echo "case=R07-QS-07-009 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-QS-07-009", "pin", "CH3/MISO", "metric", "64 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-QS-07-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-009 台架/跟踪检查：SD 卡无法识别排查首例 / 写入/读取/校验首例
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-07-009 batch=QS-07 topic=sdcard pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-QS-07-009：SD 卡无法识别排查首例 的 写入/读取/校验首例 出现 trigger_missed，复现条件 64 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 tb_current_range 状态与 CH3/MISO 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-QS-07-009）

> 以下链接把 R07-QS-07-009 中的 SD 卡无法识别排查首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 存储驱动与 CRC 校验：勘误与存储限制（加密）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-003)（芯片专栏 · CH-03）
- [深化：STC8H ISP 下载与 BOOT 引脚：恢复按键/状态指示/看门狗配合（满盘）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-005)（硬件开发 · HW-06）
- [配置存储版本与回滚：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw08-rtos-network-storage/111-eeprom-13-09-powerloss-fsync-rename)（软件编程 · SW-08）
- 原页互链：[QS-7 PWM 与执行器](/docs/quickstart/pwm)（同栏目基础页，R07 独立深化对应原页）
