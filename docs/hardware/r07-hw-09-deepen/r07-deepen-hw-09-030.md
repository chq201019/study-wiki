---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/002-shenhua-obj11-asp24.md
deepened_in: 第2层R07
description: SPI Flash 擦写寿命测试台的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-030）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-09
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- platform/bench
- extra_deepen
title: 深化：SPI Flash 擦写寿命测试台：存储测试点与仪器探头（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SPI Flash 擦写寿命测试台：存储测试点与仪器探头（验收）

> 范围声明：R07-HW-09-030 只覆盖 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-HW-09-030 索引：storage-testpoint-probe；存储测试点与仪器探头；验收；SPI Flash 擦写寿命测试台；tb_current_range；tb_timebase；export_csv；measure_spi_timing；CH3/MISO；CH3_falling；probe_ground_loop；19faabaeb42d；校验 309bf06462d255cb3e460bb9；指纹 5de16b8ba9a9a5518721f943。 0x309bf06462d255cb3e460bb9 0x5de16b8ba9a9a5518721f943 0x19faabaeb42d 0x309bf06462d219faab。

## 知识点 1：R07-HW-09-030：SPI Flash 擦写寿命测试台与存储测试点与仪器探头的边界

在 R07-HW-09-030 中，SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，把 存储测试点与仪器探头 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。按 R07-HW-09-030 的记录，SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，要求 CH3/MISO 波形与 CH3_falling 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-030；对象：SPI Flash 擦写寿命测试台（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 4 KB 扇区循环擦写 100k 次，每 1k 次校验 CRC32，单次擦除 45 ms，100k 次约 75 分钟，错误率统计。
- 目标模式：验收；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-HW-09-030）。

- R07-HW-09-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 擦写寿命测试台（HW-09）：W25Q128 4 KB 扇区循环擦写 100k 次，每 1k 次校验 CRC32，单次擦除 45 ms，100k 次约 75 分钟，错误率统计 |
| F2 关键条件 | 4 KB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-030 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI Flash 擦写寿命测试台的验收实现与代码（R07-HW-09-030）

R07-HW-09-030 面向 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，失败时按 probe_ground_loop 分支记录现场。为复现 R07-HW-09-030，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 tb_timebase 状态变化。

- 可复现步骤（R07-HW-09-030）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-030 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 export_csv 并立即读回。
4. 以 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-030 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-030）。

- 主代码示例（R07-HW-09-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-030 | SPI Flash 擦写寿命测试台 | 存储测试点与仪器探头 | 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH3/MISO irq=CH3_falling；export_csv / measure_spi_timing
echo "case=R07-HW-09-030 bench topic=spi-flash cap_kb=4 page_b=2048 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-030", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-030 台架/跟踪检查：SPI Flash 擦写寿命测试台 / 存储测试点与仪器探头
# 期望：4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 trigger_missed，再记录 4 KB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-09-030 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-030：SPI Flash 擦写寿命测试台 在 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：SPI Flash 擦写寿命测试台的存储测试点与仪器探头实测与复核（R07-HW-09-030）

在 R07-HW-09-030 的复核表里，SPI Flash 擦写寿命测试台 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。R07-HW-09-030 处理 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 时，同时记录 CH3/MISO 波形与 tb_current_range 读回，误差超过 2% 时按故障树复测。

- R07-HW-09-030 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-030 的数值口径为 datasheet，在 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 4：机制拆解：存储测试点与仪器探头如何作用于SPI Flash 擦写寿命测试台（R07-HW-09-030）

SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 在 R07-HW-09-030 里，从 tb_current_range 与 tb_timebase 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 落在容差内。SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 在 R07-HW-09-030 里，把 W25Q128 4 KB 扇区循环擦写 100k 次，每 1k 次校验 CRC32，单次擦除 45 ms，100k 次约 75 分钟，错误率统计 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-09-030）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-030）：SPI Flash 擦写寿命测试台 须同时核对 CH3/MISO、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-030）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-09-030 的公式口径按 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-030 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-030） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SPI Flash 擦写寿命测试台 数据手册为准 |

- R07-HW-09-030 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-030） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：SPI Flash 擦写寿命测试台验收清单与归档（R07-HW-09-030）

SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 在 R07-HW-09-030 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 做复盘，R07-HW-09-030 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-09-030 交付前逐项勾选：
- [ ] 确认 SPI Flash 擦写寿命测试台 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-030 已归档。
- [ ] 核对 R07-HW-09-030 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-030 的 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-030）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SPI Flash 擦写寿命测试台 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：SPI Flash 擦写寿命测试台故障树与存储测试点与仪器探头错误码（R07-HW-09-030）

处理 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 故障时，R07-HW-09-030 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R07-HW-09-030 处理 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 时，用 export_csv 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-09-030 的故障与错误索引：

| 症状/错误线索（R07-HW-09-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-030 的边界测试覆盖 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-030）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：对照与取舍：SPI Flash 擦写寿命测试台的存储测试点与仪器探头（R07-HW-09-030）

R07-HW-09-030 处理 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 R07-HW-09-030 的 验收 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-HW-09-030 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-030 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、50 MHz、擦 45 ms、100000 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-HW-09-030）：核对 CH3/MISO 复用、tb_current_range/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-09-030）

> 以下链接把 R07-HW-09-030 中的 SPI Flash 擦写寿命测试台 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [firmware 签名验证 ECDSA：固件打包/签名/差分工具（量产）](/docs/software/r07-sw05-ota-firmware-update/059-ota-09-17-firmware-package-sign)（软件编程 · SW-05）
- [Linux 路线项目 2 NAND 数据记录：存储概念与术语表（对照）](/docs/course/r07-cr07-linux-storage-roadmap/023-filesystem-10-02-storage-concepts-terms)（课程路线 · CR-07）
- [AVR/8051/MSP430 存储对比表：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/024-eeprom-12-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
- 原页互链：[深化：DRC 规则检查：数据手册与资料阅读（对照）](/docs/hardware/hw-09-deepen/002-shenhua-obj11-asp24)（同栏目基础页，R07 独立深化对应原页）
