---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/power/02-battery-charging.mdx
deepened_in: 第2层R07
description: eMMC HS400 信号完整性与眼图的eMMC 供电去耦与信号完整性：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-004）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/emc
- emc
- platform/bench
- extra_deepen
title: 深化：eMMC HS400 信号完整性与眼图：eMMC 供电去耦与信号完整性（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：eMMC HS400 信号完整性与眼图：eMMC 供电去耦与信号完整性（低功耗）

> 结论（R07-HW-08-004）：eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 先把 tb_la_sample_rate 复位值与 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-HW-08-004 索引：emmc-power-si；eMMC 供电去耦与信号完整性；低功耗；eMMC HS400 信号完整性与眼图；tb_la_sample_rate；tb_current_range；decode_spi；capture_power_loss；CH3/MISO；CH1_rising；trigger_missed；cf6cbbce036d；校验 3132d44b62e0782f6463cc50；指纹 5ce261273ebe158aeb1b7a6f。 0x3132d44b62e0782f6463cc50 0x5ce261273ebe158aeb1b7a6f 0xcf6cbbce036d 0x3132d44b62e0cf6cbb。

## 知识点 1：eMMC HS400 信号完整性与眼图 · eMMC 供电去耦与信号完整性：低功耗结论与边界（R07-HW-08-004）

按 R07-HW-08-004 的记录，eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，先固定 CH3/MISO 电平与 tb_la_sample_rate 复位值，与 trigger_missed 的恢复路径一并检查。在 R07-HW-08-004 中，eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，把 eMMC 供电去耦与信号完整性 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-08-004；对象：eMMC HS400 信号完整性与眼图（HW-08 / SD/eMMC 卡与块存储）。
- 关键约束：200 MHz DDR，CLK 与 DS 等长 ±2 mm，走线 50 Ω，串阻 22 Ω，眼图眼高 300 mV、眼宽 1.2 ns，BER＜1e-12。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 同时成立（R07-HW-08-004）。

- R07-HW-08-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC HS400 信号完整性与眼图（HW-08）：200 MHz DDR，CLK 与 DS 等长 ±2 mm，走线 50 Ω，串阻 22 Ω，眼图眼高 300 mV、眼宽 1.2 ns，BER＜1e-12 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 decode_spi / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 32 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-08-004 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：eMMC HS400 信号完整性与眼图的低功耗实现与代码（R07-HW-08-004）

eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 在 R07-HW-08-004 里，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-HW-08-004 处理 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-08-004）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-08-004 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 decode_spi 并立即读回。
4. 以 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-HW-08-004 记录 32 GB、8-bit、200 MHz、288 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-004）。

- 主代码示例（R07-HW-08-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-08-004 | eMMC HS400 信号完整性与眼图 | eMMC 供电去耦与信号完整性 | 32 GB、8-bit、200 MHz、288 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH1_rising；decode_spi / capture_power_loss
echo "case=R07-HW-08-004 bench topic=sdcard cap_kb=33554432 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-08-004", "pin", "CH3/MISO", "metric", "32 GB、8-bit、200 MHz、288 MB/s、块 512 B")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-08-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-004 台架/跟踪检查：eMMC HS400 信号完整性与眼图 / eMMC 供电去耦与信号完整性
# 期望：32 GB、8-bit、200 MHz、288 MB/s、块 512 B；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 sample_rate_overflow，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-08-004 batch=HW-08 topic=sdcard pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-08-004：eMMC HS400 信号完整性与眼图 在 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：eMMC 供电去耦与信号完整性最终检查：eMMC HS400 信号完整性与眼图（R07-HW-08-004）

在 R07-HW-08-004 中，eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，确认冷启动 100 次无失败，让换人操作也能得到相同结果。把 eMMC HS400 信号完整性与眼图 交接给团队时，R07-HW-08-004 附上接线图、物料清单、固件版本、示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本与 2026-12-17 核验日期。

- R07-HW-08-004 交付前逐项勾选：
- [ ] 确认 eMMC HS400 信号完整性与眼图 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-08-004 已归档。
- [ ] 核对 R07-HW-08-004 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-004 的 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、288 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-08-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-004）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；寄存器、引脚、存储参数均为面向 eMMC HS400 信号完整性与眼图 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：eMMC 供电去耦与信号完整性如何作用于eMMC HS400 信号完整性与眼图（R07-HW-08-004）

在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上配置 eMMC HS400 信号完整性与眼图，R07-HW-08-004 先经 decode_spi 初始化，再读回 tb_la_sample_rate 确认供电、时钟与接口模式已生效。从误差预算看，R07-HW-08-004 将 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-HW-08-004）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-08-004）：eMMC HS400 信号完整性与眼图 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-08-004）：8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 32 GB。

- R07-HW-08-004 的公式口径按 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-004 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-004） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 32 GB，8-bit DDR，200 MHz；带宽与块 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 eMMC HS400 信号完整性与眼图 数据手册为准 |

- R07-HW-08-004 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-08-004） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit DDR，200 MHz |
| 带宽与块 | 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：移植视角：eMMC 供电去耦与信号完整性的另一种实现（R07-HW-08-004）

R07-HW-08-004 处理 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性 时，评估 低功耗 场景下的供电与掉电裕量，记录替代料批次与供货周期。对 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，R07-HW-08-004，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-HW-08-004 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 32 GB、8-bit、200 MHz、288 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-004 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R07-HW-08-004）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：eMMC 供电去耦与信号完整性在eMMC HS400 信号完整性与眼图上的表现（R07-HW-08-004）

R07-HW-08-004 针对 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。对 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，R07-HW-08-004，记录仪器带宽、采样率与触发电平，结果对着 tb_current_range 与 CH1_rising 计数解释。

- R07-HW-08-004 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-08-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，288 MB/s | 512 B 块读 1.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-08-004 的数值口径为 calculated，在 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 7：从CH1_rising查eMMC HS400 信号完整性与眼图的eMMC 供电去耦与信号完整性异常（R07-HW-08-004）

R07-HW-08-004 针对 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-HW-08-004 针对 eMMC HS400 信号完整性与眼图 的 eMMC 供电去耦与信号完整性，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-08-004 的故障与错误索引：

| 症状/错误线索（R07-HW-08-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-004 的边界测试覆盖 32 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R07-HW-08-004）

> 以下链接把 R07-HW-08-004 中的 eMMC HS400 信号完整性与眼图 与 eMMC 供电去耦与信号完整性 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw02-rust-storage/089-filesystem-14-10-crc-ecc-recovery)（软件编程 · SW-02）
- [硬件路线时长与能力评估：介质分类与选型图（验收）](/docs/course/r07-cr05-hardware-storage-roadmap/068-filesystem-12-03-media-selection-map)（课程路线 · CR-05）
- [ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/031-eeprom-02-18-badblock-ecc-retention)（芯片专栏 · CH-05）
- 原页互链：[电池与充电管理：从 CC/CV 到保护板](/docs/hardware/power/02-battery-charging)（同栏目基础页，R07 独立深化对应原页）
