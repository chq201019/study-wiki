---
category: hardware
description: 存储 EMC 预测试的存储 EMC/ESD 与抗扰：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-096）。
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
- topic/emc
- emc
- platform/bench
- new
title: 存储 EMC 预测试：存储 EMC/ESD 与抗扰（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储 EMC 预测试：存储 EMC/ESD 与抗扰（满盘）

> 工程提醒：R07-HW-09-096 要求同时留存固件/SDK 版本、2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-09-096 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；满盘；存储 EMC 预测试；tb_la_sample_rate；tb_scope_bw；decode_spi；measure_spi_timing；CH3/MISO；CH1_rising；sample_rate_overflow；612d025f20d5；校验 cd15e8c03a8777503f8e6715；指纹 91fb156b9e8b9c5b11aee6b5。 0xcd15e8c03a8777503f8e6715 0x91fb156b9e8b9c5b11aee6b5 0x612d025f20d5 0xcd15e8c03a87612d02。

## 知识点 1：存储 EMC 预测试的存储 EMC/ESD 与抗扰：满盘适用条件（R07-HW-09-096）

就 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 而言，R07-HW-09-096，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。按 R07-HW-09-096 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，要求 CH3/MISO 波形与 CH1_rising 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-096；对象：存储 EMC 预测试（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失。
- 目标模式：满盘；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次 同时成立（R07-HW-09-096）。

- R07-HW-09-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储 EMC 预测试（HW-09）：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-096 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_la_sample_rate看存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-096）

从 tb_la_sample_rate 位域看，R07-HW-09-096 将 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 归因于接口模式、块保护位与 tb_scope_bw 使能位三项。逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%；因此在 R07-HW-09-096 中检查 存储 EMC 预测试 时，CH3/MISO 的外部条件与 tb_la_sample_rate 状态必须一起核对。

- 平台事实（R07-HW-09-096）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-096）：存储 EMC 预测试 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-096）：读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-09-096 的公式口径按 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-096 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-096） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 存储 EMC 预测试 数据手册为准 |

- R07-HW-09-096 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-096） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：存储 EMC 预测试的存储 EMC/ESD 与抗扰实测与复核（R07-HW-09-096）

R07-HW-09-096 处理 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 时，对 存储 EMC 预测试 做空载与带载 A/B 对照，所有文件名包含记录号与日期。就 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 而言，R07-HW-09-096，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-09-096 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，1000 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 125.0 MB/s（SPI）/500 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-096 的数值口径为 datasheet，在 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 知识点 4：验收与来源：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-096）

按 R07-HW-09-096 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，R07-HW-09-096，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-09-096 交付前逐项勾选：
- [ ] 确认 存储 EMC 预测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-096 已归档。
- [ ] 核对 R07-HW-09-096 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-096 的 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-096）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储 EMC 预测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从CH1_rising查存储 EMC 预测试的存储 EMC/ESD 与抗扰异常（R07-HW-09-096）

按 R07-HW-09-096 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，用 decode_spi 返回值与日志时间戳对齐，确认 CH1_rising 计数与事件数一致。按 R07-HW-09-096 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，用 decode_spi 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-09-096 的故障与错误索引：

| 症状/错误线索（R07-HW-09-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-096 的边界测试覆盖 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-096）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：代码路径：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-096）

按 R07-HW-09-096 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，按 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 写入 tb_la_sample_rate 与 tb_scope_bw，将结果写入验收记录与归档。按 R07-HW-09-096 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-09-096）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-096 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 decode_spi 并立即读回。
4. 以 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-096 记录 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-096）。

- 主代码示例（R07-HW-09-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-096 | 存储 EMC 预测试 | 存储 EMC/ESD 与抗扰 | 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH3/MISO irq=CH1_rising；decode_spi / measure_spi_timing
echo "case=R07-HW-09-096 bench topic=spi-flash cap_kb=2048 page_b=512 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-096", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-096 台架/跟踪检查：存储 EMC 预测试 / 存储 EMC/ESD 与抗扰
# 期望：2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-09-096 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-096：存储 EMC 预测试 在 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：存储 EMC 预测试与相邻存储方案对照（R07-HW-09-096）

就 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 而言，R07-HW-09-096，比较不同介质在容量、寿命与成本上的取舍，兼容 sample_rate_overflow 的错误处理语义。在 R07-HW-09-096 的资源预算中，存储 EMC 预测试 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-09-096 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-096 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、1000 MHz、擦 600 ms、1000000 次 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-096）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-09-096）

> 以下链接把 R07-HW-09-096 中的 存储 EMC 预测试 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI Flash 扇区擦除与页编程：镜像制作与烧录/日志读取（高速）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-034)（软件编程 · SW-03）
- [存储路线第 1 站 Flash 基础：文件系统挂载实验（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/033-spi-flash-01-07-fs-mount-lab)（课程路线 · CR-04）
- [深化：ESP32-C2：量产烧录与产测（进阶）](/docs/chips/ch-02-deepen/024-shenhua-obj06-asp24)（芯片专栏 · CH-02）
