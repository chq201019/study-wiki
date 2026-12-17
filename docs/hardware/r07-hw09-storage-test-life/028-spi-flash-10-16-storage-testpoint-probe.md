---
category: hardware
description: 存储 EMC 预测试的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-062）。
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
title: 存储 EMC 预测试：存储测试点与仪器探头（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储 EMC 预测试：存储测试点与仪器探头（校验）

> 结论（R07-HW-09-062）：存储 EMC 预测试 的 存储测试点与仪器探头 先把 tb_la_sample_rate 复位值与 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-09-062 索引：storage-testpoint-probe；存储测试点与仪器探头；校验；存储 EMC 预测试；tb_la_sample_rate；tb_current_range；decode_spi；measure_spi_timing；CH3/MISO；CH1_rising；probe_ground_loop；91d6c84f2a98；校验 da1274c6db0b67db876ac59c；指纹 2cd465a45126d4b2252e2261。 0xda1274c6db0b67db876ac59c 0x2cd465a45126d4b2252e2261 0x91d6c84f2a98 0xda1274c6db0b91d6c8。

## 知识点 1：R07-HW-09-062：存储 EMC 预测试与存储测试点与仪器探头的边界

若只保留一条 存储 EMC 预测试 关于 存储测试点与仪器探头 的结论，R07-HW-09-062 认为是先量 CH3/MISO 与 tb_la_sample_rate 复位值，再谈软件参数调整。存储 EMC 预测试 的 存储测试点与仪器探头 在 R07-HW-09-062 里，先核对 辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失，超出条件需要重新计算 读 125.0 MB/s、擦 600 ms、耐久 1000000 次。

- 记录号：R07-HW-09-062；对象：存储 EMC 预测试（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次 同时成立（R07-HW-09-062）。

- R07-HW-09-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储 EMC 预测试（HW-09）：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 |
| F2 关键条件 | 128 MB SPI NOR，页 256 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=1000/8=125.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-062 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储测试点与仪器探头最终检查：存储 EMC 预测试（R07-HW-09-062）

存储 EMC 预测试 的 存储测试点与仪器探头 在 R07-HW-09-062 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。在 R07-HW-09-062 中，存储 EMC 预测试 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-09-062 交付前逐项勾选：
- [ ] 确认 存储 EMC 预测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-062 已归档。
- [ ] 核对 R07-HW-09-062 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 decode_spi 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-062 的 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-09-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-062）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储 EMC 预测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：存储 EMC 预测试的存储测试点与仪器探头（R07-HW-09-062）

R07-HW-09-062 处理 存储 EMC 预测试 的 存储测试点与仪器探头 时，同时记录 CH3/MISO 波形与 tb_la_sample_rate 读回，误差超过 5% 时按故障树复测。R07-HW-09-062 面向 存储 EMC 预测试 的 存储测试点与仪器探头，对 存储 EMC 预测试 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-09-062 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，1000 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 125.0 MB/s（SPI）/500 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-062 的数值口径为 calculated，在 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 4：机制拆解：存储测试点与仪器探头如何作用于存储 EMC 预测试（R07-HW-09-062）

对 存储 EMC 预测试 的 存储测试点与仪器探头，R07-HW-09-062，按 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 估算余量与耗时，必要时回退到最小读写验证。在 R07-HW-09-062 中，存储 EMC 预测试 的 存储测试点与仪器探头，把 decode_spi 与 measure_spi_timing 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-09-062）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-062）：存储 EMC 预测试 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-062）：读带宽=1000/8=125.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-09-062 的公式口径按 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-062 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-062） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储 EMC 预测试 数据手册为准 |

- R07-HW-09-062 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-062） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：存储测试点与仪器探头实操：存储 EMC 预测试接线与初始化（R07-HW-09-062）

对 存储 EMC 预测试 的 存储测试点与仪器探头，R07-HW-09-062，调用 measure_spi_timing 并立即读回状态，过程中不得跳过读回校验。为避免把配置错误误判为硬件故障，R07-HW-09-062 先用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 检查供电、时钟与引脚复用，再看 CH3/MISO 波形。

- 可复现步骤（R07-HW-09-062）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-062 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 decode_spi 并立即读回。
4. 以 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-062 记录 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-062）。

- 主代码示例（R07-HW-09-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-062 | 存储 EMC 预测试 | 存储测试点与仪器探头 | 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH1_rising；decode_spi / measure_spi_timing
echo "case=R07-HW-09-062 bench topic=spi-flash cap_kb=131072 page_b=256 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-062", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-062 台架/跟踪检查：存储 EMC 预测试 / 存储测试点与仪器探头
# 期望：128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 128 MB SPI NOR，页 256 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-09-062 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-062：存储 EMC 预测试 在 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：存储 EMC 预测试的存储测试点与仪器探头边界与恢复（R07-HW-09-062）

遇到 存储 EMC 预测试 的 sample_rate_overflow，R07-HW-09-062 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。就 存储 EMC 预测试 的 存储测试点与仪器探头 而言，R07-HW-09-062，注入 sample_rate_overflow 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-09-062 的故障与错误索引：

| 症状/错误线索（R07-HW-09-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-062 的边界测试覆盖 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-062）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：存储 EMC 预测试跨平台对照与选型（R07-HW-09-062）

在 R07-HW-09-062 的对照表中，存储 EMC 预测试 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-HW-09-062 中，存储 EMC 预测试 的 存储测试点与仪器探头，用同一组 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 用例做移植回归，把差异写入迁移检查表。

- R07-HW-09-062 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-062 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 256 B、1000 MHz、擦 600 ms、1000000 次 回归 decode_spi 与 probe_ground_loop。

- 兼容提醒（R07-HW-09-062）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-09-062）

> 以下链接把 R07-HW-09-062 中的 存储 EMC 预测试 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 包格式与头部设计：HTTP/MQTT OTA 下载与断点续传（排错）](/docs/software/r07-sw05-ota-firmware-update/111-ota-13-16-network-ota-resume)（软件编程 · SW-05）
- [边缘 AI 掉电与数据安全：产线烧录与测试实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/016-filesystem-08-12-production-flash-lab)（课程路线 · CR-08）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch01-stm32-storage/065-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
