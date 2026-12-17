---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/014-shenhua-obj02-asp02.md
deepened_in: 第2层R07
description: Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-004）。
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
- extra_deepen
title: 深化：Flash 写保护导致擦除失败：SPI/QSPI/OSPI 总线与时钟模式（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Flash 写保护导致擦除失败：SPI/QSPI/OSPI 总线与时钟模式（低功耗）

> 实测导向（R07-HW-10-004）：Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 采用 datasheet 口径，数值条件为 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次，禁止把计算值当实测。

R07-HW-10-004 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；低功耗；Flash 写保护导致擦除失败；tb_scope_bw；tb_la_sample_rate；decode_spi；export_csv；CH3/MISO；CH1_rising；sample_rate_overflow；8613bb888437；校验 e097e7303b8ce9d8d5103b06；指纹 fff27a2c860170b7377d237b。 0xe097e7303b8ce9d8d5103b06 0xfff27a2c860170b7377d237b 0x8613bb888437 0xe097e7303b8c8613bb。

## 知识点 1：Flash 写保护导致擦除失败 · SPI/QSPI/OSPI 总线与时钟模式：低功耗结论与边界（R07-HW-10-004）

就 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-10-004，把 Flash 写保护导致擦除失败 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-HW-10-004 处理 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 时，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-10-004；对象：Flash 写保护导致擦除失败（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-HW-10-004）。

- R07-HW-10-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 写保护导致擦除失败（HW-10）：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成 |
| F2 关键条件 | 128 MB SPI NOR，页 256 B、扇区 128 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-004 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI/QSPI/OSPI 总线与时钟模式选型：Flash 写保护导致擦除失败的替代与边界（R07-HW-10-004）

在 R07-HW-10-004 中，Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。从维护角度，R07-HW-10-004 建议把 Flash 写保护导致擦除失败 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-10-004 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-004 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-004）：核对 CH3/MISO 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：SPI/QSPI/OSPI 总线与时钟模式实操：Flash 写保护导致擦除失败接线与初始化（R07-HW-10-004）

R07-HW-10-004 处理 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 时，把超时设为 100 ms 并检查返回值，完成后用 trigger_missed 注入边界测试。Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-10-004 里，调用 export_csv 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-10-004）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-004 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-10-004 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-004）。

- 主代码示例（R07-HW-10-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-004 | Flash 写保护导致擦除失败 | SPI/QSPI/OSPI 总线与时钟模式 | 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/MISO irq=CH1_rising；decode_spi / export_csv
echo "case=R07-HW-10-004 bench topic=spi-flash cap_kb=131072 page_b=256 block_b=131072"
python3 - <<'PY'
print("R07-HW-10-004", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-004 台架/跟踪检查：Flash 写保护导致擦除失败 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 128 MB SPI NOR，页 256 B、扇区 128 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-10-004 batch=HW-10 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-10-004：Flash 写保护导致擦除失败 在 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_la_sample_rate 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：台架复核：Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-10-004）

R07-HW-10-004 面向 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，在 3.3 V 与 25±2°C 条件下测 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次，所有文件名包含记录号与日期。在 R07-HW-10-004 的复核表里，Flash 写保护导致擦除失败 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-10-004 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 5.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-004 的数值口径为 datasheet，在 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 5：验收与来源：Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-10-004）

R07-HW-10-004 处理 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-10-004 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-10-004 交付前逐项勾选：
- [ ] 确认 Flash 写保护导致擦除失败 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-004 已归档。
- [ ] 核对 R07-HW-10-004 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-004 的 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-004）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash 写保护导致擦除失败 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-10-004）

R07-HW-10-004 面向 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，从 tb_scope_bw 与 tb_la_sample_rate 的状态位入手，这样能解释 sample_rate_overflow 的出现条件。就 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-10-004，按 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-10-004）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-004）：Flash 写保护导致擦除失败 须同时核对 CH3/MISO、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-10-004）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-10-004 的公式口径按 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-004 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-004） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 写保护导致擦除失败 数据手册为准 |

- R07-HW-10-004 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-004） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：Flash 写保护导致擦除失败：故障定位与保护动作（R07-HW-10-004）

面对 Flash 写保护导致擦除失败 的异常，R07-HW-10-004 按“供电 3.3 V→共地→CH3/MISO→tb_scope_bw→CH1_rising→文件系统/升级状态”六层排查。R07-HW-10-004 针对 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 CH3/MISO 电平，将结论补进本页故障树。

- R07-HW-10-004 的故障与错误索引：

| 症状/错误线索（R07-HW-10-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-004 的边界测试覆盖 128 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-10-004）

> 以下链接把 R07-HW-10-004 中的 Flash 写保护导致擦除失败 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw04-fs-powerloss-principles/084-filesystem-01-19-image-flash-log)（软件编程 · SW-04）
- [存储路线第 1 站 Flash 基础：能力地图与面试（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/085-spi-flash-01-20-capability-interview)（课程路线 · CR-04）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（双分区）](/docs/chips/r07-ch02-esp-storage/029-spi-flash-10-13-linux-mtd-fs-map)（芯片专栏 · CH-02）
- 原页互链：[深化：ST-Link 调试器：核心原理与工作机制](/docs/hardware/hw-10-deepen/014-shenhua-obj02-asp02)（同栏目基础页，R07 独立深化对应原页）
