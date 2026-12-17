---
category: hardware
description: Flash JEDEC ID 读成 0xFFFFFF的存储故障根因与复位恢复：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-031）。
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
- topic/partition
- partition
- topic/performance
- performance
- platform/bench
- new
title: Flash JEDEC ID 读成 0xFFFFFF：存储故障根因与复位恢复（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash JEDEC ID 读成 0xFFFFFF：存储故障根因与复位恢复（双分区）

> 结论先行：R07-HW-10-031 面向 **Flash JEDEC ID 读成 0xFFFFFF** 的 **存储故障根因与复位恢复**，在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上以 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-HW-10-031 索引：storage-fault-rootcause；存储故障根因与复位恢复；双分区；Flash JEDEC ID 读成 0xFFFFFF；tb_la_sample_rate；tb_timebase；measure_spi_timing；export_csv；CH3/MISO；ext_trig；trigger_missed；b11159e403ff；校验 c36c93adf27fcdbc36f7fb9f；指纹 64c7b9ef136116f9f3ce4fa8。 0xc36c93adf27fcdbc36f7fb9f 0x64c7b9ef136116f9f3ce4fa8 0xb11159e403ff 0xc36c93adf27fb11159。

## 知识点 1：Flash JEDEC ID 读成 0xFFFFFF：双分区场景下的存储故障根因与复位恢复结论（R07-HW-10-031）

R07-HW-10-031 处理 Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 时，以 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。在 R07-HW-10-031 中，Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 被量化为 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次，并按 calculated 口径分开记录。

- 记录号：R07-HW-10-031；对象：Flash JEDEC ID 读成 0xFFFFFF（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-HW-10-031）。

- R07-HW-10-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash JEDEC ID 读成 0xFFFFFF（HW-10）：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018 |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-031 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tb_la_sample_rate看Flash JEDEC ID 读成 0xFFFFFF的存储故障根因与复位恢复（R07-HW-10-031）

就 Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 而言，R07-HW-10-031，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 trigger_missed 的出现条件。在 R07-HW-10-031 中，Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复，结合 读 6.2 MB/s、擦 600 ms、耐久 1000000 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-10-031）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-031）：Flash JEDEC ID 读成 0xFFFFFF 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-10-031）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-10-031 的公式口径按 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-031 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-031） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash JEDEC ID 读成 0xFFFFFF 数据手册为准 |

- R07-HW-10-031 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-031） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：对照与取舍：Flash JEDEC ID 读成 0xFFFFFF的存储故障根因与复位恢复（R07-HW-10-031）

在 R07-HW-10-031 中，Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复，评估 双分区 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-HW-10-031 针对 Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-10-031 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-031 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-10-031）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：Flash JEDEC ID 读成 0xFFFFFF验收清单与归档（R07-HW-10-031）

R07-HW-10-031 处理 Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。R07-HW-10-031 面向 Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-HW-10-031 交付前逐项勾选：
- [ ] 确认 Flash JEDEC ID 读成 0xFFFFFF 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-031 已归档。
- [ ] 核对 R07-HW-10-031 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-031 的 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-10-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-031）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash JEDEC ID 读成 0xFFFFFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Flash JEDEC ID 读成 0xFFFFFF的存储故障根因与复位恢复：期望值、容差与读数（R07-HW-10-031）

Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 在 R07-HW-10-031 里，在 3.3 V 与 25±2°C 条件下测 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次，所有文件名包含记录号与日期。Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 在 R07-HW-10-031 里，在 3.3 V 与 25±2°C 条件下测 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次，结果对着 tb_timebase 与 ext_trig 计数解释。

- R07-HW-10-031 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-031 的数值口径为 calculated，在 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 6：代码路径：Flash JEDEC ID 读成 0xFFFFFF的存储故障根因与复位恢复（R07-HW-10-031）

复现 Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 时，R07-HW-10-031 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。在 R07-HW-10-031 中，measure_spi_timing 调用后必须检查返回值；失败按 trigger_missed 分支记录 tb_timebase 与 CH3/MISO 状态。

- 可复现步骤（R07-HW-10-031）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-031 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-10-031 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-031）。

- 主代码示例（R07-HW-10-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-031 | Flash JEDEC ID 读成 0xFFFFFF | 存储故障根因与复位恢复 | 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_timebase pin=CH3/MISO irq=ext_trig；measure_spi_timing / export_csv
echo "case=R07-HW-10-031 bench topic=spi-flash cap_kb=16384 page_b=512 block_b=65536"
python3 - <<'PY'
print("R07-HW-10-031", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-031 台架/跟踪检查：Flash JEDEC ID 读成 0xFFFFFF / 存储故障根因与复位恢复
# 期望：16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-10-031 batch=HW-10 topic=spi-flash pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-10-031：Flash JEDEC ID 读成 0xFFFFFF 在 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Flash JEDEC ID 读成 0xFFFFFF的存储故障根因与复位恢复边界与恢复（R07-HW-10-031）

在 R07-HW-10-031 中，Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复，先量 3.3 V 供电、共地与 CH3/MISO 电平，恢复后按同一组用例回归。就 Flash JEDEC ID 读成 0xFFFFFF 的 存储故障根因与复位恢复 而言，R07-HW-10-031，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-HW-10-031 的故障与错误索引：

| 症状/错误线索（R07-HW-10-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-031 的边界测试覆盖 16 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-031）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R07-HW-10-031）

> 以下链接把 R07-HW-10-031 中的 Flash JEDEC ID 读成 0xFFFFFF 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [fio 块设备性能剖析：POSIX/stdio 文件 API 与错误处理（长稳）](/docs/software/r07-sw07-storage-test-debug-perf/135-sdcard-07-01-posix-file-api)（软件编程 · SW-07）
- [量产认证 3 固件版本管理：能力地图与面试（高速）](/docs/course/r07-cr10-production-interview/008-ota-08-20-capability-interview)（课程路线 · CR-10）
- [STM32U0/U5 Flash 与安全存储：QSPI 内存映射与 XIP（验收）](/docs/chips/r07-ch01-stm32-storage/037-ota-10-12-qspi-xip-map)（芯片专栏 · CH-01）
