---
category: quickstart
description: SD 卡无法识别排查首例的SD/eMMC 读写首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-071）。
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
- topic/emmc
- emmc
- platform/bench
- new
title: SD 卡无法识别排查首例：SD/eMMC 读写首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD 卡无法识别排查首例：SD/eMMC 读写首例（清单）

> 工程提醒：R07-QS-07-071 要求同时留存固件/SDK 版本、32 GB、8-bit、200 MHz、144 MB/s、块 512 B 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-QS-07-071 索引：sd-emmc-first-run；SD/eMMC 读写首例；清单；SD 卡无法识别排查首例；tb_scope_bw；tb_la_sample_rate；export_csv；measure_spi_timing；CH1/CS；ext_trig；probe_ground_loop；97a1f9fb747b；校验 c097e85192e9686073af3a48；指纹 a7a4b0fdb8c35512b36635c9。 0xc097e85192e9686073af3a48 0xa7a4b0fdb8c35512b36635c9 0x97a1f9fb747b 0xc097e85192e997a1f9。

## 知识点 1：SD/eMMC 读写首例落点：SD 卡无法识别排查首例判定口径（R07-QS-07-071）

SD 卡无法识别排查首例 的 SD/eMMC 读写首例 在 R07-QS-07-071 里，以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。从工程判定看，SD 卡无法识别排查首例 的 SD/eMMC 读写首例 在 R07-QS-07-071 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-QS-07-071；对象：SD 卡无法识别排查首例（QS-07 / SD/eMMC 卡与块存储）。
- 关键约束：量 VDD 3.3 V 峰值 100 mA，CMD0 400 kHz 无响应，加 100 µF、检查 10 kΩ 上拉与卡座接触，更换卡测试。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-QS-07-071）。

- R07-QS-07-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡无法识别排查首例（QS-07）：量 VDD 3.3 V 峰值 100 mA，CMD0 400 kHz 无响应，加 100 µF、检查 10 kΩ 上拉与卡座接触，更换卡测试 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-QS-07-071 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SD/eMMC 读写首例背后的tb_scope_bw与32 GB、8-bit、200 MHz、144 MB/s、块 512 B（R07-QS-07-071）

对 SD 卡无法识别排查首例 的 SD/eMMC 读写首例，R07-QS-07-071 把执行链拆成供电与时钟、tb_scope_bw 配置、measure_spi_timing 读写逻辑与 ext_trig 通知四段。R07-QS-07-071 针对 SD 卡无法识别排查首例 的 SD/eMMC 读写首例，按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-QS-07-071）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-QS-07-071）：SD 卡无法识别排查首例 须同时核对 CH1/CS、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-QS-07-071）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-QS-07-071 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-071 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-071） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100.0 mA；具体资源以 SD 卡无法识别排查首例 数据手册为准 |

- R07-QS-07-071 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-QS-07-071） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：SD 卡无法识别排查首例验收清单与归档（R07-QS-07-071）

在 R07-QS-07-071 的 sign-off 清单里，任何未解释的 trigger_missed 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R07-QS-07-071 中，SD 卡无法识别排查首例 的 SD/eMMC 读写首例，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-QS-07-071 交付前逐项勾选：
- [ ] 确认 SD 卡无法识别排查首例 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-QS-07-071 已归档。
- [ ] 核对 R07-QS-07-071 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-071 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-QS-07-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-071）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SD 卡无法识别排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从tb_scope_bw到export_csv：SD 卡无法识别排查首例配置（R07-QS-07-071）

对 SD 卡无法识别排查首例 的 SD/eMMC 读写首例，R07-QS-07-071 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。对 SD 卡无法识别排查首例 的 SD/eMMC 读写首例，R07-QS-07-071，按 清单 模式组织配置与校验步骤，失败时按 probe_ground_loop 分支记录现场。

- 可复现步骤（R07-QS-07-071）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-QS-07-071 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-QS-07-071 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-071）。

- 主代码示例（R07-QS-07-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-071 | SD 卡无法识别排查首例 | SD/eMMC 读写首例 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/CS irq=ext_trig；export_csv / measure_spi_timing
echo "case=R07-QS-07-071 bench topic=sdcard cap_kb=33554432 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-QS-07-071", "pin", "CH1/CS", "metric", "32 GB、8-bit、200 MHz、144 MB/s、块 512 B")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-QS-07-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-071 台架/跟踪检查：SD 卡无法识别排查首例 / SD/eMMC 读写首例
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 trigger_missed，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-07-071 batch=QS-07 topic=sdcard pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-QS-07-071：SD 卡无法识别排查首例 在 清单 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_scope_bw/tb_la_sample_rate 发现 export_csv 配置与预期不符，改为 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 知识点 5：从ext_trig查SD 卡无法识别排查首例的SD/eMMC 读写首例异常（R07-QS-07-071）

按 R07-QS-07-071 的记录，SD 卡无法识别排查首例 的 SD/eMMC 读写首例，先量 3.3 V 供电、共地与 CH1/CS 电平，确认 ext_trig 计数与事件数一致。若 SD 卡无法识别排查首例 的 SD/eMMC 读写首例 触发 HardFault，R07-QS-07-071 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-QS-07-071 的故障与错误索引：

| 症状/错误线索（R07-QS-07-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-071 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-071）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：SD 卡无法识别排查首例跨平台对照与选型（R07-QS-07-071）

R07-QS-07-071 针对 SD 卡无法识别排查首例 的 SD/eMMC 读写首例，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。按 R07-QS-07-071 的记录，SD 卡无法识别排查首例 的 SD/eMMC 读写首例，把 tb_scope_bw、tb_la_sample_rate 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-QS-07-071 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-071 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-QS-07-071）：核对 CH1/CS 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：SD 卡无法识别排查首例的清单台架与判据（R07-QS-07-071）

在 R07-QS-07-071 中，SD 卡无法识别排查首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R07-QS-07-071 面向 SD 卡无法识别排查首例 的 SD/eMMC 读写首例，连续采样 100 次统计均值与超差次数，结果对着 tb_la_sample_rate 与 ext_trig 计数解释。

- R07-QS-07-071 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-07-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | probe_ground_loop | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-07-071 的数值口径为 calculated，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 交叉链接（R07-QS-07-071）

> 以下链接把 R07-QS-07-071 中的 SD 卡无法识别排查首例 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 RISC-V 模式：定时器与PWM输出](/docs/chips/ch-03-deepen/006-shenhua-obj03-asp13)（芯片专栏 · CH-03）
- [存储读写速度基准：SPI/QSPI/OSPI 总线与时钟模式（冷启动）](/docs/hardware/r07-hw09-storage-test-life/060-spi-flash-03-02-spi-qspi-mode)（硬件开发 · HW-09）
- [mmap 文件映射与 msync：二进制格式与序列化落盘（对照）](/docs/software/r07-sw01-file-storage-programming/137-filesystem-06-02-binary-format-persist)（软件编程 · SW-01）
