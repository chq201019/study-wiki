---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/010-shenhua-obj01-asp16.md
deepened_in: 第2层R07
description: 坏块扫描与标记的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-029）。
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
- topic/nand
- nand
- platform/bench
- extra_deepen
title: 深化：坏块扫描与标记：存储测试点与仪器探头
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：坏块扫描与标记：存储测试点与仪器探头

> 记录 R07-HW-09-029：HW-09 的 坏块扫描与标记 在 存储测试点与仪器探头 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-09-029 索引：storage-testpoint-probe；存储测试点与仪器探头；基础；坏块扫描与标记；tb_current_range；tb_scope_bw；capture_power_loss；export_csv；CH2/SCK；CH3_falling；sample_rate_overflow；22e3f1660f50；校验 601a3869988e154fd05eb019；指纹 e31597f37270cabd9cbfac21。 0x601a3869988e154fd05eb019 0xe31597f37270cabd9cbfac21 0x22e3f1660f50 0x601a3869988e22e3f1。

## 知识点 1：坏块扫描与标记：基础场景下的存储测试点与仪器探头结论（R07-HW-09-029）

在 R07-HW-09-029 中，坏块扫描与标记 的 存储测试点与仪器探头，把 坏块扫描与标记 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 10.0 MB/s、擦 1200 ms、耐久 100000 次。R07-HW-09-029 面向 坏块扫描与标记 的 存储测试点与仪器探头，以 1.8 V 供电与 tb_scope_bw 状态为起判条件，与 sample_rate_overflow 的恢复路径一并检查。

- 记录号：R07-HW-09-029；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-HW-09-029）。

- R07-HW-09-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 4 MB SPI NAND，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-029 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：坏块扫描与标记的存储测试点与仪器探头实测与复核（R07-HW-09-029）

R07-HW-09-029 的测量顺序是：静态电压与共地，再 CH2/SCK 波形与 CH3_falling 计数，然后带载测 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次，最后做掉电与恢复。在 R07-HW-09-029 的 基础 实测卡里，坏块扫描与标记 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-09-029 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-029 的数值口径为 datasheet，在 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 3：坏块扫描与标记验收清单与归档（R07-HW-09-029）

在 R07-HW-09-029 的 sign-off 清单里，任何未解释的 trigger_missed 日志、未关闭的警告或临时跳线都不得进入下一阶段。R07-HW-09-029 针对 坏块扫描与标记 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-09-029 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-029 已归档。
- [ ] 核对 R07-HW-09-029 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-029 的 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-029）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：坏块扫描与标记接线、配置与代码（R07-HW-09-029）

R07-HW-09-029 面向 坏块扫描与标记 的 存储测试点与仪器探头，按 基础 模式组织配置与校验步骤，完成后用 trigger_missed 注入边界测试。R07-HW-09-029 处理 坏块扫描与标记 的 存储测试点与仪器探头 时，把超时设为 100 ms 并检查返回值，完成后用 trigger_missed 注入边界测试。

- 可复现步骤（R07-HW-09-029）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-029 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R07-HW-09-029 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-029）。

- 主代码示例（R07-HW-09-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-029 | 坏块扫描与标记 | 存储测试点与仪器探头 | 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH2/SCK irq=CH3_falling；capture_power_loss / export_csv
echo "case=R07-HW-09-029 bench topic=spi-flash cap_kb=4096 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-HW-09-029", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-029 台架/跟踪检查：坏块扫描与标记 / 存储测试点与仪器探头
# 期望：4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 4 MB SPI NAND，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年
echo "case=R07-HW-09-029 batch=HW-09 topic=spi-flash pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-09-029：坏块扫描与标记 的 存储测试点与仪器探头 出现 sample_rate_overflow，复现条件 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次；保存 tb_scope_bw 状态与 CH2/SCK 波形后排除外围，确认 capture_power_loss 返回值被忽略，补错误检查后通过。

## 知识点 5：坏块扫描与标记的存储测试点与仪器探头边界与恢复（R07-HW-09-029）

就 坏块扫描与标记 的 存储测试点与仪器探头 而言，R07-HW-09-029，对比正常与失败现场的 tb_current_range 读回，确认 CH3_falling 计数与事件数一致。在 R07-HW-09-029 的排错记录里，坏块扫描与标记 的 存储测试点与仪器探头 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-HW-09-029 的故障与错误索引：

| 症状/错误线索（R07-HW-09-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-029 的边界测试覆盖 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-029）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：机制拆解：存储测试点与仪器探头如何作用于坏块扫描与标记（R07-HW-09-029）

坏块扫描与标记 的 存储测试点与仪器探头 在 R07-HW-09-029 里，从 tb_current_range 与 tb_scope_bw 的状态位入手，与下方平台参数速查表交叉核对。R07-HW-09-029 面向 坏块扫描与标记 的 存储测试点与仪器探头，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-HW-09-029）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-029）：坏块扫描与标记 须同时核对 CH2/SCK、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-029）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-HW-09-029 的公式口径按 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-029 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-029） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-029 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-029） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：存储测试点与仪器探头选型：坏块扫描与标记的替代与边界（R07-HW-09-029）

在 R07-HW-09-029 的对照表中，坏块扫描与标记 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-HW-09-029 中，坏块扫描与标记 的 存储测试点与仪器探头，用同一组 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 用例做移植回归，条件变化后重新核算余量。

- R07-HW-09-029 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-029 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-029）：核对 CH2/SCK 复用、tb_current_range/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-09-029）

> 以下链接把 R07-HW-09-029 中的 坏块扫描与标记 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ext4 断电恢复与 fsck：LittleFS 挂载/目录/原子写（满盘）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-024)（软件编程 · SW-04）
- [存储路线项目 3 双向同步配置：介质分类与选型图（低功耗）](/docs/course/r07-cr04-embedded-storage-roadmap/027-eeprom-11-03-media-selection-map)（课程路线 · CR-04）
- [STM32 存储实测基线与验收：SDIO/SDMMC 与 SD 卡（排错）](/docs/chips/r07-ch01-stm32-storage/066-ota-18-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[深化：原理图符号：EMC与防护设计（复盘）](/docs/hardware/hw-09-deepen/010-shenhua-obj01-asp16)（同栏目基础页，R07 独立深化对应原页）
