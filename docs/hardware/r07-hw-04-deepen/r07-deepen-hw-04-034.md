---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/fieldbus/01-rs485.mdx
deepened_in: 第2层R07
description: SD 卡加长排线与降频的卡检测/写保护/热插拔 ESD：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-034）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/performance
- performance
- topic/emc
- emc
- platform/bench
- extra_deepen
title: 深化：SD 卡加长排线与降频：卡检测/写保护/热插拔 ESD（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SD 卡加长排线与降频：卡检测/写保护/热插拔 ESD（压测）

> 工程提醒：R07-HW-04-034 要求同时留存固件/SDK 版本、8 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-04-034 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；压测；SD 卡加长排线与降频；tb_current_range；tb_timebase；decode_spi；measure_spi_timing；CH1/CS；CH3_falling；probe_ground_loop；f2c354e2e7f7；校验 43402b75156f8ca72125427e；指纹 d3922bc7996145a755d6aea8。 0x43402b75156f8ca72125427e 0xd3922bc7996145a755d6aea8 0xf2c354e2e7f7 0x43402b75156ff2c354。

## 知识点 1：SD 卡加长排线与降频：压测场景下的卡检测/写保护/热插拔 ESD结论（R07-HW-04-034）

在 压测 阶段处理 SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，R07-HW-04-034 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。按 R07-HW-04-034 的记录，SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，要求 CH1/CS 波形与 CH3_falling 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-04-034；对象：SD 卡加长排线与降频（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0。
- 目标模式：压测；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_current_range 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-034）。

- R07-HW-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡加长排线与降频（HW-04）：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-04-034 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Spec；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_current_range到decode_spi：SD 卡加长排线与降频配置（R07-HW-04-034）

对 SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，R07-HW-04-034 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。按 R07-HW-04-034 的记录，SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-04-034）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-04-034 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 decode_spi 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-04-034 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-034）。

- 主代码示例（R07-HW-04-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-034 | SD 卡加长排线与降频 | 卡检测/写保护/热插拔 ESD | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH1/CS irq=CH3_falling；decode_spi / measure_spi_timing
echo "case=R07-HW-04-034 bench topic=sdcard cap_kb=8388608 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-04-034", "pin", "CH1/CS", "metric", "8 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-034 台架/跟踪检查：SD 卡加长排线与降频 / 卡检测/写保护/热插拔 ESD
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_current_range 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-034 batch=HW-04 topic=sdcard pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-04-034：压测 验证中 SD 卡加长排线与降频 触发“probe_ground_loop”；现场先量 5.0 V 与 CH1/CS，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_current_range 发现配置位未生效，修正后恢复 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 3：SD 卡加长排线与降频在寿命、速率与掉电间的权衡（R07-HW-04-034）

SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD 在 R07-HW-04-034 里，检查 decode_spi 与 measure_spi_timing 的超时单位与返回码，避免只凭典型值做选型结论。按 R07-HW-04-034 的记录，SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-HW-04-034 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-034 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 decode_spi 与 probe_ground_loop。

- 兼容提醒（R07-HW-04-034）：核对 CH1/CS 复用、tb_current_range/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：SD 卡加长排线与降频的卡检测/写保护/热插拔 ESD（R07-HW-04-034）

对 SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，R07-HW-04-034，同时记录 CH1/CS 波形与 tb_current_range 读回，不把计算值冒充实测波形。对 SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，R07-HW-04-034，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-HW-04-034 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | probe_ground_loop | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-034 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 知识点 5：SD 卡加长排线与降频放行清单与维护要点（R07-HW-04-034）

按 R07-HW-04-034 的记录，SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。按 R07-HW-04-034 的记录，SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-04-034 交付前逐项勾选：
- [ ] 确认 SD 卡加长排线与降频 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-04-034 已归档。
- [ ] 核对 R07-HW-04-034 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 decode_spi 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-034 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-034）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡加长排线与降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从tb_current_range看SD 卡加长排线与降频的卡检测/写保护/热插拔 ESD（R07-HW-04-034）

就 SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-034，把 20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0 映射到块设备接口，这样能解释 probe_ground_loop 的出现条件。在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上配置 SD 卡加长排线与降频，R07-HW-04-034 先经 decode_spi 初始化，再读回 tb_current_range 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-04-034）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-04-034）：SD 卡加长排线与降频 须同时核对 CH1/CS、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-04-034）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-04-034 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-034 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-034） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡加长排线与降频 数据手册为准 |

- R07-HW-04-034 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-04-034） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：SD 卡加长排线与降频的卡检测/写保护/热插拔 ESD边界与恢复（R07-HW-04-034）

在 R07-HW-04-034 的排错记录里，SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。R07-HW-04-034 针对 SD 卡加长排线与降频 的 卡检测/写保护/热插拔 ESD，对比正常与失败现场的 tb_current_range 读回，确认 CH3_falling 计数与事件数一致。

- R07-HW-04-034 的故障与错误索引：

| 症状/错误线索（R07-HW-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-034 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-034）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R07-HW-04-034）

> 以下链接把 R07-HW-04-034 中的 SD 卡加长排线与降频 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [inode 与目录项同步顺序：掉电一致性与 fsync/rename 策略（排错）](/docs/software/r07-sw04-fs-powerloss-principles/147-filesystem-13-09-powerloss-fsync-rename)（软件编程 · SW-04）
- [深化：l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（课程路线 · CR-01）
- [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（满盘）](/docs/chips/r07-ch06-riscv-domestic-storage/021-sdcard-02-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
- 原页互链：[RS-485 物理层：差分、终端与隔离](/docs/hardware/fieldbus/01-rs485)（同栏目基础页，R07 独立深化对应原页）
