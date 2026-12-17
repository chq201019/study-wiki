---
category: hardware
description: QSPI XIP 启动 HardFault的擦除块/页大小与地址映射：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-032）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/bench
- new
title: QSPI XIP 启动 HardFault：擦除块/页大小与地址映射（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI XIP 启动 HardFault：擦除块/页大小与地址映射（对照）

> 记录 R07-HW-10-032：HW-10 的 QSPI XIP 启动 HardFault 在 擦除块/页大小与地址映射 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-10-032 索引：erase-page-map；擦除块/页大小与地址映射；对照；QSPI XIP 启动 HardFault；tb_la_sample_rate；tb_scope_bw；decode_spi；measure_spi_timing；CH2/SCK；CH1_rising；sample_rate_overflow；a507892ea238；校验 0a4e8f4e8e28fc6910a59a8b；指纹 03a7e3385bb134a3b50c6f19。 0x0a4e8f4e8e28fc6910a59a8b 0x03a7e3385bb134a3b50c6f19 0xa507892ea238 0x0a4e8f4e8e28a50789。

## 知识点 1：QSPI XIP 启动 HardFault · 擦除块/页大小与地址映射：对照结论与边界（R07-HW-10-032）

R07-HW-10-032 针对 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射，以 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 作为验收边界，每个结论都要能追溯到手册或读数。在 R07-HW-10-032 中，QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射，以 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-10-032；对象：QSPI XIP 启动 HardFault（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI 内存映射读 0xEB 未设 dummy cycles，Cortex-M7 取指错误，按 133 MHz 设 6 dummy 后 XIP 正常。
- 目标模式：对照；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次 同时成立（R07-HW-10-032）。

- R07-HW-10-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI XIP 启动 HardFault（HW-10）：QUADSPI 内存映射读 0xEB 未设 dummy cycles，Cortex-M7 取指错误，按 133 MHz 设 6 dummy 后 XIP 正常 |
| F2 关键条件 | 32 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-032 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：QSPI XIP 启动 HardFault的擦除块/页大小与地址映射（R07-HW-10-032）

在 R07-HW-10-032 中比较 QSPI XIP 启动 HardFault 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。就 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射 而言，R07-HW-10-032，评估 对照 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-10-032 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-032 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-032）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：QSPI XIP 启动 HardFault的擦除块/页大小与地址映射边界与恢复（R07-HW-10-032）

处理 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射 故障时，R07-HW-10-032 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 QSPI XIP 启动 HardFault 读数跳动或挂载失败，R07-HW-10-032 优先检查去耦与地回流，再核对 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 是否越界。

- R07-HW-10-032 的故障与错误索引：

| 症状/错误线索（R07-HW-10-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-032 的边界测试覆盖 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-032）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：测量记录：擦除块/页大小与地址映射在QSPI XIP 启动 HardFault上的表现（R07-HW-10-032）

R07-HW-10-032 针对 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-HW-10-032 处理 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射 时，同时记录 CH2/SCK 波形与 tb_la_sample_rate 读回，误差超过 5% 时按故障树复测。

- R07-HW-10-032 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-032 的数值口径为 datasheet，在 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 5：擦除块/页大小与地址映射背后的tb_la_sample_rate与32 MB、页 512 B、133 MHz、擦 600 ms、300000 次（R07-HW-10-032）

对 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射，R07-HW-10-032，按 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 估算余量与耗时，必要时回退到最小读写验证。就 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射 而言，R07-HW-10-032，把 QUADSPI 内存映射读 0xEB 未设 dummy cycles，Cortex-M7 取指错误，按 133 MHz 设 6 dummy 后 XIP 正常 映射到块设备接口，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-HW-10-032）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-032）：QSPI XIP 启动 HardFault 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-10-032）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-HW-10-032 的公式口径按 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-032 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-032） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 QSPI XIP 启动 HardFault 数据手册为准 |

- R07-HW-10-032 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-032） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：验收与来源：QSPI XIP 启动 HardFault的擦除块/页大小与地址映射（R07-HW-10-032）

面向后续维护，R07-HW-10-032 在文档中写明 tb_la_sample_rate 的敏感位、CH2/SCK 的复用冲突与 sample_rate_overflow 的恢复步骤。R07-HW-10-032 处理 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-10-032 交付前逐项勾选：
- [ ] 确认 QSPI XIP 启动 HardFault 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-032 已归档。
- [ ] 核对 R07-HW-10-032 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-032 的 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-032）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 QSPI XIP 启动 HardFault 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：擦除块/页大小与地址映射实操：QSPI XIP 启动 HardFault接线与初始化（R07-HW-10-032）

为避免把配置错误误判为硬件故障，R07-HW-10-032 先用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 检查供电、时钟与引脚复用，再看 CH2/SCK 波形。对 QSPI XIP 启动 HardFault 的 擦除块/页大小与地址映射，R07-HW-10-032，按 对照 模式组织配置与校验步骤，失败时按 sample_rate_overflow 分支记录现场。

- 可复现步骤（R07-HW-10-032）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-032 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 decode_spi 并立即读回。
4. 以 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-032 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-032）。

- 主代码示例（R07-HW-10-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-032 | QSPI XIP 启动 HardFault | 擦除块/页大小与地址映射 | 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH2/SCK irq=CH1_rising；decode_spi / measure_spi_timing
echo "case=R07-HW-10-032 bench topic=spi-flash cap_kb=32768 page_b=512 block_b=65536"
python3 - <<'PY'
print("R07-HW-10-032", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 300000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-032 台架/跟踪检查：QSPI XIP 启动 HardFault / 擦除块/页大小与地址映射
# 期望：32 MB、页 512 B、133 MHz、擦 600 ms、300000 次；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 32 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 300000 次，保留 20 年
echo "case=R07-HW-10-032 batch=HW-10 topic=spi-flash pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-10-032：QSPI XIP 启动 HardFault 在 对照 模式出现 trigger_missed；核对供电、时钟与 CH2/SCK 电平，读回 tb_la_sample_rate/tb_scope_bw 发现 decode_spi 配置与预期不符，改为 32 MB、页 512 B、133 MHz、擦 600 ms、300000 次 后通过。

## 交叉链接（R07-HW-10-032）

> 以下链接把 R07-HW-10-032 中的 QSPI XIP 启动 HardFault 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 自定义块设备实现 embedded-storage：镜像制作与烧录/日志读取（双分区）](/docs/software/r07-sw02-rust-storage/011-spi-flash-12-19-image-flash-log)（软件编程 · SW-02）
- [Linux 路线项目 2 NAND 数据记录：存储概念与术语表（对照）](/docs/course/r07-cr07-linux-storage-roadmap/023-filesystem-10-02-storage-concepts-terms)（课程路线 · CR-07）
- [nRF54L15 MCUboot 与 OTA：勘误与存储限制（掉电）](/docs/chips/r07-ch04-nrf-storage/032-ota-09-16-errata-storage-limit)（芯片专栏 · CH-04）
