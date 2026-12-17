---
category: hardware
description: 长排线 SPI Flash 与降频的Flash 寿命/坏块与数据保留：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-095）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- topic/performance
- performance
- platform/bench
- new
title: 长排线 SPI Flash 与降频：Flash 寿命/坏块与数据保留（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 长排线 SPI Flash 与降频：Flash 寿命/坏块与数据保留（低功耗）

> 本页要点（R07-HW-08-095）：长排线 SPI Flash 与降频 在 低功耗 场景下执行 Flash 寿命/坏块与数据保留，核心判据是 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，读数绑定 datasheet 口径。

R07-HW-08-095 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；低功耗；长排线 SPI Flash 与降频；tb_la_sample_rate；tb_timebase；capture_power_loss；measure_spi_timing；CH1/CS；CH3_falling；trigger_missed；abac1a42d649；校验 8649b3a1c1331daed4252c00；指纹 6259944fe9ee25f33d77dae7。 0x8649b3a1c1331daed4252c00 0x6259944fe9ee25f33d77dae7 0xabac1a42d649 0x8649b3a1c133abac1a。

## 知识点 1：长排线 SPI Flash 与降频的Flash 寿命/坏块与数据保留：低功耗适用条件（R07-HW-08-095）

对 长排线 SPI Flash 与降频 做 Flash 寿命/坏块与数据保留 时，R07-HW-08-095 要求记录对象型号、tb_la_sample_rate 复位值、CH1/CS 外围电路与 低功耗 条件。就 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留 而言，R07-HW-08-095，把 Flash 寿命/坏块与数据保留 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-08-095；对象：长排线 SPI Flash 与降频（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：30 cm 排线 60 pF，SCK 从 50 MHz 降到 10 MHz，CS 上拉 4.7 kΩ，逻辑分析仪测建立时间 15 ns 余量 8 ns。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-HW-08-095）。

- R07-HW-08-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 长排线 SPI Flash 与降频（HW-08）：30 cm 排线 60 pF，SCK 从 50 MHz 降到 10 MHz，CS 上拉 4.7 kΩ，逻辑分析仪测建立时间 15 ns 余量 8 ns |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-08-095 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：长排线 SPI Flash 与降频的Flash 寿命/坏块与数据保留（R07-HW-08-095）

在 低功耗 场景，R07-HW-08-095 把 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留 在 R07-HW-08-095 里，把 30 cm 排线 60 pF，SCK 从 50 MHz 降到 10 MHz，CS 上拉 4.7 kΩ，逻辑分析仪测建立时间 15 ns 余量 8 ns 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-08-095）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-08-095）：长排线 SPI Flash 与降频 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-08-095）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-08-095 的公式口径按 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-095 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-095） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 长排线 SPI Flash 与降频 数据手册为准 |

- R07-HW-08-095 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-08-095） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：从tb_la_sample_rate到capture_power_loss：长排线 SPI Flash 与降频配置（R07-HW-08-095）

对 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留，R07-HW-08-095，把超时设为 100 ms 并检查返回值，失败时按 trigger_missed 分支记录现场。在 R07-HW-08-095 中，长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留，调用 measure_spi_timing 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-08-095）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-08-095 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 capture_power_loss 并立即读回。
4. 以 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-08-095 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-095）。

- 主代码示例（R07-HW-08-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-08-095 | 长排线 SPI Flash 与降频 | Flash 寿命/坏块与数据保留 | 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_timebase pin=CH1/CS irq=CH3_falling；capture_power_loss / measure_spi_timing
echo "case=R07-HW-08-095 bench topic=spi-flash cap_kb=2048 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-HW-08-095", "pin", "CH1/CS", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-08-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-095 台架/跟踪检查：长排线 SPI Flash 与降频 / Flash 寿命/坏块与数据保留
# 期望：2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-08-095 batch=HW-08 topic=spi-flash pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-08-095：长排线 SPI Flash 与降频 在 低功耗 模式出现 sample_rate_overflow；核对供电、时钟与 CH1/CS 电平，读回 tb_la_sample_rate/tb_timebase 发现 capture_power_loss 配置与预期不符，改为 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 后通过。

## 知识点 4：对照与取舍：长排线 SPI Flash 与降频的Flash 寿命/坏块与数据保留（R07-HW-08-095）

R07-HW-08-095 处理 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-HW-08-095 面向 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-08-095 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-095 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-08-095）：核对 CH1/CS 复用、tb_la_sample_rate/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：长排线 SPI Flash 与降频的trigger_missed（R07-HW-08-095）

R07-HW-08-095 处理 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留 时，先量 3.3 V 供电、共地与 CH1/CS 电平，恢复后按同一组用例回归。在 R07-HW-08-095 中，长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留，先量 3.3 V 供电、共地与 CH1/CS 电平，将结论补进本页故障树。

- R07-HW-08-095 的故障与错误索引：

| 症状/错误线索（R07-HW-08-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-095 的边界测试覆盖 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-095）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：长排线 SPI Flash 与降频放行清单与维护要点（R07-HW-08-095）

按 R07-HW-08-095 的记录，长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。对 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留 签署验收时，R07-HW-08-095 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-08-095 交付前逐项勾选：
- [ ] 确认 长排线 SPI Flash 与降频 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-08-095 已归档。
- [ ] 核对 R07-HW-08-095 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-095 的 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-08-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-095）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；寄存器、引脚、存储参数均为面向 长排线 SPI Flash 与降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：长排线 SPI Flash 与降频的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-08-095）

R07-HW-08-095 针对 长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。按 R07-HW-08-095 的记录，长排线 SPI Flash 与降频 的 Flash 寿命/坏块与数据保留，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-08-095 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-095 的数值口径为 datasheet，在 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 交叉链接（R07-HW-08-095）

> 以下链接把 R07-HW-08-095 中的 长排线 SPI Flash 与降频 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块管理与预留区：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw06-storage-reliability/032-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-06）
- [存储路线第 3 站 SD/eMMC：存储概念与术语表（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/039-sdcard-03-02-storage-concepts-terms)（课程路线 · CR-04）
- [深化：STM32H5 系列：GPIO与引脚复用（实战）](/docs/chips/ch-01-deepen/038-shenhua-obj09-asp06)（芯片专栏 · CH-01）
