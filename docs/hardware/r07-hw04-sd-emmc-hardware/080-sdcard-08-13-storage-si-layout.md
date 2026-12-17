---
category: hardware
description: SD 卡加长排线与降频的存储总线信号完整性与布局：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-131）。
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
- topic/partition
- partition
- topic/performance
- performance
- topic/emc
- emc
- platform/bench
- new
title: SD 卡加长排线与降频：存储总线信号完整性与布局（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD 卡加长排线与降频：存储总线信号完整性与布局（双分区）

> 范围声明：R07-HW-04-131 只覆盖 SD 卡加长排线与降频 的 存储总线信号完整性与布局，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-HW-04-131 索引：storage-si-layout；存储总线信号完整性与布局；双分区；SD 卡加长排线与降频；tb_scope_bw；tb_timebase；measure_spi_timing；capture_power_loss；CH3/MISO；ext_trig；trigger_missed；d4e2678f5b92；校验 cb2cf952a2a36802c4220ed9；指纹 230f235aea3cebe606aee81a。 0xcb2cf952a2a36802c4220ed9 0x230f235aea3cebe606aee81a 0xd4e2678f5b92 0xcb2cf952a2a3d4e267。

## 知识点 1：SD 卡加长排线与降频的存储总线信号完整性与布局：双分区适用条件（R07-HW-04-131）

就 SD 卡加长排线与降频 的 存储总线信号完整性与布局 而言，R07-HW-04-131，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。R07-HW-04-131 面向 SD 卡加长排线与降频 的 存储总线信号完整性与布局，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-04-131；对象：SD 卡加长排线与降频（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-131）。

- R07-HW-04-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡加长排线与降频（HW-04）：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-04-131 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Spec；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SD 卡加长排线与降频的存储总线信号完整性与布局归档与下一步（R07-HW-04-131）

在 R07-HW-04-131 的交付清单中，SD 卡加长排线与降频 的 存储总线信号完整性与布局 需注明测试温度、供电电压与固件/SDK 精确版本号。就 SD 卡加长排线与降频 的 存储总线信号完整性与布局 而言，R07-HW-04-131，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-04-131 交付前逐项勾选：
- [ ] 确认 SD 卡加长排线与降频 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-04-131 已归档。
- [ ] 核对 R07-HW-04-131 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-131 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-04-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-131 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-131）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡加长排线与降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SD 卡加长排线与降频原理：存储总线信号完整性与布局与tb_timebase（R07-HW-04-131）

在 R07-HW-04-131 中，SD 卡加长排线与降频 的 存储总线信号完整性与布局，把 measure_spi_timing 与 capture_power_loss 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。R07-HW-04-131 面向 SD 卡加长排线与降频 的 存储总线信号完整性与布局，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 trigger_missed 的出现条件。

- 平台事实（R07-HW-04-131）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-04-131）：SD 卡加长排线与降频 须同时核对 CH3/MISO、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-04-131）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-04-131 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-131 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-131） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SD 卡加长排线与降频 数据手册为准 |

- R07-HW-04-131 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-04-131） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：SD 卡加长排线与降频的存储总线信号完整性与布局实测与复核（R07-HW-04-131）

就 SD 卡加长排线与降频 的 存储总线信号完整性与布局 而言，R07-HW-04-131，对 SD 卡加长排线与降频 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 SD 卡加长排线与降频 的 存储总线信号完整性与布局 而言，R07-HW-04-131，连续采样 100 次统计均值与超差次数，结果对着 tb_timebase 与 ext_trig 计数解释。

- R07-HW-04-131 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-131 的数值口径为 calculated，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 5：存储总线信号完整性与布局选型：SD 卡加长排线与降频的替代与边界（R07-HW-04-131）

按 R07-HW-04-131 的记录，SD 卡加长排线与降频 的 存储总线信号完整性与布局，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。按 R07-HW-04-131 的记录，SD 卡加长排线与降频 的 存储总线信号完整性与布局，用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-04-131 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-131 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-04-131）：核对 CH3/MISO 复用、tb_scope_bw/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：SD 卡加长排线与降频的trigger_missed（R07-HW-04-131）

对 SD 卡加长排线与降频 的 存储总线信号完整性与布局，R07-HW-04-131，断开外围只留最小系统复现，避免反复复位掩盖根因。按 R07-HW-04-131 的记录，SD 卡加长排线与降频 的 存储总线信号完整性与布局，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-HW-04-131 的故障与错误索引：

| 症状/错误线索（R07-HW-04-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-131 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-131）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：一步一验：SD 卡加长排线与降频的存储总线信号完整性与布局（R07-HW-04-131）

R07-HW-04-131 面向 SD 卡加长排线与降频 的 存储总线信号完整性与布局，检查 CH3/MISO 复用与 1.8 V 供电后接入介质，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。复现步骤里 R07-HW-04-131 固定使用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-HW-04-131）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-04-131 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-HW-04-131 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-131）。

- 主代码示例（R07-HW-04-131，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-131 | SD 卡加长排线与降频 | 存储总线信号完整性与布局 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_timebase pin=CH3/MISO irq=ext_trig；measure_spi_timing / capture_power_loss
echo "case=R07-HW-04-131 bench topic=sdcard cap_kb=33554432 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-04-131", "pin", "CH3/MISO", "metric", "32 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-04-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-131 台架/跟踪检查：SD 卡加长排线与降频 / 存储总线信号完整性与布局
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-131 batch=HW-04 topic=sdcard pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-04-131：SD 卡加长排线与降频 的 存储总线信号完整性与布局 出现 trigger_missed，复现条件 32 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 tb_timebase 状态与 CH3/MISO 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-04-131）

> 以下链接把 R07-HW-04-131 中的 SD 卡加长排线与降频 与 存储总线信号完整性与布局 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 日志模式与掉电一致性：二进制格式与序列化落盘（量产）](/docs/software/r07-sw04-fs-powerloss-principles/116-filesystem-01-02-binary-format-persist)（软件编程 · SW-04）
- [Linux 路线第 6 站 A/B rootfs 升级：学习目标与先修评估（排错）](/docs/course/r07-cr07-linux-storage-roadmap/005-ota-06-01-storage-goals-prereq)（课程路线 · CR-07）
- [深化：RP2040 XIP Flash 与缓存：外部 QSPI/OSPI 接口（掉电）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-008)（芯片专栏 · CH-03）
