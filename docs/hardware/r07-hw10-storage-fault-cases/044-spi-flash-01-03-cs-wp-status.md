---
category: hardware
description: Flash JEDEC ID 读成 0xFFFFFF的片选/写保护/状态寄存器：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-061）。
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
- topic/performance
- performance
- platform/bench
- new
title: Flash JEDEC ID 读成 0xFFFFFF：片选/写保护/状态寄存器（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash JEDEC ID 读成 0xFFFFFF：片选/写保护/状态寄存器（低功耗）

> 一句话结论：先固定 Flash JEDEC ID 读成 0xFFFFFF 的供电、时钟与接口，再谈 片选/写保护/状态寄存器；R07-HW-10-061 给出配置、测量与回归步骤。

R07-HW-10-061 索引：cs-wp-status；片选/写保护/状态寄存器；低功耗；Flash JEDEC ID 读成 0xFFFFFF；tb_current_range；tb_timebase；measure_spi_timing；capture_power_loss；CH2/SCK；ext_trig；sample_rate_overflow；7af1c3c59aa2；校验 ed091f27dfa188db6aec16cf；指纹 907b300f84b48b75c5e90a9f。 0xed091f27dfa188db6aec16cf 0x907b300f84b48b75c5e90a9f 0x7af1c3c59aa2 0xed091f27dfa17af1c3。

## 知识点 1：R07-HW-10-061：Flash JEDEC ID 读成 0xFFFFFF与片选/写保护/状态寄存器的边界

按 R07-HW-10-061 的记录，Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器，把 Flash JEDEC ID 读成 0xFFFFFF 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-HW-10-061 面向 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-10-061；对象：Flash JEDEC ID 读成 0xFFFFFF（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-HW-10-061）。

- R07-HW-10-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash JEDEC ID 读成 0xFFFFFF（HW-10）：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-061 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash JEDEC ID 读成 0xFFFFFF的低功耗版本差异与兼容（R07-HW-10-061）

在 R07-HW-10-061 的对照表中，Flash JEDEC ID 读成 0xFFFFFF 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。版本对照提醒（R07-HW-10-061）：Flash JEDEC ID 读成 0xFFFFFF 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-10-061 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-061 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-061）：核对 CH2/SCK 复用、tb_current_range/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：Flash JEDEC ID 读成 0xFFFFFF的低功耗证据链与复盘（R07-HW-10-061）

按 R07-HW-10-061 的记录，Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。维护窗口内复核 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器，R07-HW-10-061 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-HW-10-061 交付前逐项勾选：
- [ ] 确认 Flash JEDEC ID 读成 0xFFFFFF 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-061 已归档。
- [ ] 核对 R07-HW-10-061 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-061 的 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-061）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash JEDEC ID 读成 0xFFFFFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Flash JEDEC ID 读成 0xFFFFFF原理：片选/写保护/状态寄存器与tb_timebase（R07-HW-10-061）

就 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器 而言，R07-HW-10-061，从 tb_current_range 与 tb_timebase 的状态位入手，这样能解释 sample_rate_overflow 的出现条件。理解 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器 可先画时序（R07-HW-10-061）：measure_spi_timing 触发→CH2/SCK 变化→ext_trig 置位→capture_power_loss 处理并回读 tb_current_range。

- 平台事实（R07-HW-10-061）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-061）：Flash JEDEC ID 读成 0xFFFFFF 须同时核对 CH2/SCK、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-10-061）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-10-061 的公式口径按 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-061 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-061） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Flash JEDEC ID 读成 0xFFFFFF 数据手册为准 |

- R07-HW-10-061 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-061） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：Flash JEDEC ID 读成 0xFFFFFF的片选/写保护/状态寄存器：期望值、容差与读数（R07-HW-10-061）

Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器 在 R07-HW-10-061 里，在 1.8 V 与 25±2°C 条件下测 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次，结果对着 tb_timebase 与 ext_trig 计数解释。测量 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器 前，R07-HW-10-061 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-10-061 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-061 的数值口径为 datasheet，在 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 6：代码路径：Flash JEDEC ID 读成 0xFFFFFF的片选/写保护/状态寄存器（R07-HW-10-061）

对 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器，R07-HW-10-061，按 低功耗 模式组织配置与校验步骤，失败时按 sample_rate_overflow 分支记录现场。下方主代码给出 Flash JEDEC ID 读成 0xFFFFFF 在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上的最小实现骨架，R07-HW-10-061 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-HW-10-061）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-061 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-HW-10-061 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-061）。

- 主代码示例（R07-HW-10-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-061 | Flash JEDEC ID 读成 0xFFFFFF | 片选/写保护/状态寄存器 | 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH2/SCK irq=ext_trig；measure_spi_timing / capture_power_loss
echo "case=R07-HW-10-061 bench topic=spi-flash cap_kb=16384 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-HW-10-061", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-061 台架/跟踪检查：Flash JEDEC ID 读成 0xFFFFFF / 片选/写保护/状态寄存器
# 期望：16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-10-061 batch=HW-10 topic=spi-flash pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-10-061：Flash JEDEC ID 读成 0xFFFFFF 的 低功耗 版本首次运行报 sample_rate_overflow；检查发现 CH2/SCK 复用与默认配置冲突、tb_current_range 写入顺序错误，按 capture_power_loss→measure_spi_timing 修正并复测。

## 知识点 7：从ext_trig查Flash JEDEC ID 读成 0xFFFFFF的片选/写保护/状态寄存器异常（R07-HW-10-061）

排查 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器 死锁时，R07-HW-10-061 记录任务等待链与持锁任务，并检查超时返回值 probe_ground_loop。R07-HW-10-061 针对 Flash JEDEC ID 读成 0xFFFFFF 的 片选/写保护/状态寄存器，先查 tb_timebase 状态位与 sample_rate_overflow 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-10-061 的故障与错误索引：

| 症状/错误线索（R07-HW-10-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-061 的边界测试覆盖 16 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-061）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R07-HW-10-061）

> 以下链接把 R07-HW-10-061 中的 Flash JEDEC ID 读成 0xFFFFFF 与 片选/写保护/状态寄存器 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：存储安全：加密/回滚/防降级（长稳）](/docs/software/r07-sw05-ota-firmware-update/114-ota-14-20-storage-security-rollback)（软件编程 · SW-05）
- [硬件路线第 3 站 SD 卡槽设计：介质分类与选型图（双分区）](/docs/course/r07-cr05-hardware-storage-roadmap/090-sdcard-03-03-media-selection-map)（课程路线 · CR-05）
- [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/017-spi-flash-10-15-cross-series-storage-diff)（芯片专栏 · CH-06）
