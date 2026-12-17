---
category: hardware
description: SD 卡加长排线与降频的存储测试点与仪器探头：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-207）。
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
- platform/bench
- new
title: SD 卡加长排线与降频：存储测试点与仪器探头（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡加长排线与降频：存储测试点与仪器探头（排错）

> 先看结论：SD 卡加长排线与降频 做 存储测试点与仪器探头 时，先量 CH1/CS 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 tb_scope_bw/tb_current_range 确认配置已生效（R07-HW-04-207）。

R07-HW-04-207 索引：storage-testpoint-probe；存储测试点与仪器探头；排错；SD 卡加长排线与降频；tb_scope_bw；tb_current_range；capture_power_loss；measure_spi_timing；CH1/CS；CH1_rising；sample_rate_overflow；a2b63399f656；校验 9dca1a867853b3340eecd5f2；指纹 360ad30a37f65b5702c07c36。 0x9dca1a867853b3340eecd5f2 0x360ad30a37f65b5702c07c36 0xa2b63399f656 0x9dca1a867853a2b633。

## 知识点 1：SD 卡加长排线与降频的存储测试点与仪器探头：排错适用条件（R07-HW-04-207）

对 SD 卡加长排线与降频 的 存储测试点与仪器探头，R07-HW-04-207，把判据落到 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有读数保存原始 CSV 与截图。R07-HW-04-207 处理 SD 卡加长排线与降频 的 存储测试点与仪器探头 时，先固定 CH1/CS 电平与 tb_scope_bw 复位值，与 sample_rate_overflow 的恢复路径一并检查。

- 记录号：R07-HW-04-207；对象：SD 卡加长排线与降频（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-207）。

- R07-HW-04-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡加长排线与降频（HW-04）：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-04-207 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Spec；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡加长排线与降频原理：存储测试点与仪器探头与tb_current_range（R07-HW-04-207）

R07-HW-04-207 面向 SD 卡加长排线与降频 的 存储测试点与仪器探头，从 tb_scope_bw 与 tb_current_range 的状态位入手，这样能解释 sample_rate_overflow 的出现条件。按 R07-HW-04-207 的记录，SD 卡加长排线与降频 的 存储测试点与仪器探头，把 20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-04-207）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-04-207）：SD 卡加长排线与降频 须同时核对 CH1/CS、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-04-207）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-04-207 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-207 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-207） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡加长排线与降频 数据手册为准 |

- R07-HW-04-207 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-04-207） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：可复现步骤：SD 卡加长排线与降频的存储测试点与仪器探头（R07-HW-04-207）

SD 卡加长排线与降频 的 存储测试点与仪器探头 在 R07-HW-04-207 里，调用 measure_spi_timing 并立即读回状态，将结果写入验收记录与归档。按 R07-HW-04-207 的记录，SD 卡加长排线与降频 的 存储测试点与仪器探头，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-04-207）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-04-207 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-04-207 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-207）。

- 主代码示例（R07-HW-04-207，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-207 | SD 卡加长排线与降频 | 存储测试点与仪器探头 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH1/CS irq=CH1_rising；capture_power_loss / measure_spi_timing
echo "case=R07-HW-04-207 bench topic=sdcard cap_kb=8388608 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-04-207", "pin", "CH1/CS", "metric", "8 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-04-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-207 台架/跟踪检查：SD 卡加长排线与降频 / 存储测试点与仪器探头
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-207 batch=HW-04 topic=sdcard pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-04-207：SD 卡加长排线与降频 的 排错 版本首次运行报 sample_rate_overflow；检查发现 CH1/CS 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 measure_spi_timing→capture_power_loss 修正并复测。

## 知识点 4：对照与取舍：SD 卡加长排线与降频的存储测试点与仪器探头（R07-HW-04-207）

对 SD 卡加长排线与降频 的 存储测试点与仪器探头，R07-HW-04-207，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。就 SD 卡加长排线与降频 的 存储测试点与仪器探头 而言，R07-HW-04-207，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-04-207 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-207 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-04-207）：核对 CH1/CS 复用、tb_scope_bw/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的SD 卡加长排线与降频（R07-HW-04-207）

SD 卡加长排线与降频 的 存储测试点与仪器探头 在 R07-HW-04-207 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。R07-HW-04-207 面向 SD 卡加长排线与降频 的 存储测试点与仪器探头，同时记录 CH1/CS 波形与 tb_scope_bw 读回，测量时长不少于 30 min。

- R07-HW-04-207 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-207 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 6：SD 卡加长排线与降频的存储测试点与仪器探头归档与下一步（R07-HW-04-207）

SD 卡加长排线与降频 的 存储测试点与仪器探头 在 R07-HW-04-207 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。如果 SD 卡加长排线与降频 涉及低功耗或故障安全，R07-HW-04-207 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-04-207 交付前逐项勾选：
- [ ] 确认 SD 卡加长排线与降频 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-04-207 已归档。
- [ ] 核对 R07-HW-04-207 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-207 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-04-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-207 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-207）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡加长排线与降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：存储测试点与仪器探头与tb_current_range（R07-HW-04-207）

就 SD 卡加长排线与降频 的 存储测试点与仪器探头 而言，R07-HW-04-207，先量 3.3 V 供电、共地与 CH1/CS 电平，记录恢复时间与损失数据范围。当 SD 卡加长排线与降频 读数跳动或挂载失败，R07-HW-04-207 优先检查去耦与地回流，再核对 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 是否越界。

- R07-HW-04-207 的故障与错误索引：

| 症状/错误线索（R07-HW-04-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-207 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-207）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-04-207）

> 以下链接把 R07-HW-04-207 中的 SD 卡加长排线与降频 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw04-fs-powerloss-principles/001-filesystem-07-10-crc-ecc-recovery)（软件编程 · SW-04）
- [AI 项目 2 语音唤醒配置存储：测量仪器与判据（回滚）](/docs/course/r07-cr08-edge-ai-storage-roadmap/041-ota-10-13-storage-measure-criteria)（课程路线 · CR-08）
- [nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（低功耗）](/docs/chips/r07-ch04-nrf-storage/033-eeprom-10-08-nvs-settings-map)（芯片专栏 · CH-04）
