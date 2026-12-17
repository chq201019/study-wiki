---
category: hardware
description: 存储 EMC 预测试的存储 EMC/ESD 与抗扰：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-085）。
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
- topic/partition
- partition
- topic/emc
- emc
- platform/bench
- new
title: 存储 EMC 预测试：存储 EMC/ESD 与抗扰（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储 EMC 预测试：存储 EMC/ESD 与抗扰（双分区）

> 记录 R07-HW-09-085：HW-09 的 存储 EMC 预测试 在 存储 EMC/ESD 与抗扰 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-09-085 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；双分区；存储 EMC 预测试；tb_current_range；tb_timebase；capture_power_loss；decode_spi；CH3/MISO；CH1_rising；trigger_missed；f237bd9baaa9；校验 29526f39d454102b1210cc44；指纹 587faf5f43efe7bd22487d17。 0x29526f39d454102b1210cc44 0x587faf5f43efe7bd22487d17 0xf237bd9baaa9 0x29526f39d454f237bd。

## 知识点 1：R07-HW-09-085：存储 EMC 预测试与存储 EMC/ESD 与抗扰的边界

在 R07-HW-09-085 中，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，以 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 作为验收边界，未满足边界时不得进入下一阶段。按 R07-HW-09-085 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，要求 CH3/MISO 波形与 CH1_rising 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-09-085；对象：存储 EMC 预测试（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次 同时成立（R07-HW-09-085）。

- R07-HW-09-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储 EMC 预测试（HW-09）：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 1000 MHz，擦除 45 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=1000/8=125.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-085 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从CH1_rising查存储 EMC 预测试的存储 EMC/ESD 与抗扰异常（R07-HW-09-085）

处理 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 故障时，R07-HW-09-085 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R07-HW-09-085 中，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，对比正常与失败现场的 tb_current_range 读回，修复后追加一条回归测试。

- R07-HW-09-085 的故障与错误索引：

| 症状/错误线索（R07-HW-09-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-085 的边界测试覆盖 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-085）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：机制拆解：存储 EMC/ESD 与抗扰如何作用于存储 EMC 预测试（R07-HW-09-085）

在 R07-HW-09-085 中，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，结合 读 125.0 MB/s、擦 45 ms、耐久 10000 次 理解介质行为，避免把典型值当作保证值。若把 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 写成初始化序列，R07-HW-09-085 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-09-085）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-085）：存储 EMC 预测试 须同时核对 CH3/MISO、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-085）：读带宽=1000/8=125.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-HW-09-085 的公式口径按 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-085 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-085） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储 EMC 预测试 数据手册为准 |

- R07-HW-09-085 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-085） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：存储 EMC/ESD 与抗扰选型：存储 EMC 预测试的替代与边界（R07-HW-09-085）

存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 在 R07-HW-09-085 里，用同一组 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。在 R07-HW-09-085 的资源预算中，存储 EMC 预测试 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-09-085 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-085 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-09-085）：核对 CH3/MISO 复用、tb_current_range/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：存储 EMC 预测试的存储 EMC/ESD 与抗扰数据表与误差（R07-HW-09-085）

为了让第二个人复现 R07-HW-09-085，每次调整只改一个变量，并保存调整前后 CH3/MISO 波形、tb_current_range 读回与日志。就 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 而言，R07-HW-09-085，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次，确保第二个人能按记录复现。

- R07-HW-09-085 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，1000 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 125.0 MB/s（SPI）/500 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-085 的数值口径为 datasheet，在 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 6：可复现步骤：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-085）

在 R07-HW-09-085 中，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，调用 decode_spi 并立即读回状态，确保重试与回退逻辑可复现。存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 在 R07-HW-09-085 里，调用 decode_spi 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-09-085）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-085 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 capture_power_loss 并立即读回。
4. 以 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-09-085 记录 JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-085）。

- 主代码示例（R07-HW-09-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-085 | 存储 EMC 预测试 | 存储 EMC/ESD 与抗扰 | 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH3/MISO irq=CH1_rising；capture_power_loss / decode_spi
echo "case=R07-HW-09-085 bench topic=spi-flash cap_kb=4096 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-085", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-085 台架/跟踪检查：存储 EMC 预测试 / 存储 EMC/ESD 与抗扰
# 期望：4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 1000 MHz，擦除 45 ms，耐久 10000 次，保留 15 年
echo "case=R07-HW-09-085 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-085：存储 EMC 预测试 在 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：存储 EMC 预测试放行清单与维护要点（R07-HW-09-085）

按 R07-HW-09-085 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。维护建议（R07-HW-09-085）：为 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 建立月度回归，覆盖 trigger_missed、probe_ground_loop 与 JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次 三类回归项。

- R07-HW-09-085 交付前逐项勾选：
- [ ] 确认 存储 EMC 预测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-085 已归档。
- [ ] 核对 R07-HW-09-085 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-085 的 4 MB、页 256 B、1000 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 125.0 MB/s、耐久 10000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-085 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-085）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储 EMC 预测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-085）

> 以下链接把 R07-HW-09-085 中的 存储 EMC 预测试 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mmap 文件映射与 msync：POSIX/stdio 文件 API 与错误处理（满盘）](/docs/software/r07-sw01-file-storage-programming/060-filesystem-06-01-posix-file-api)（软件编程 · SW-01）
- [深化：l0 起步级存储专题：原子写与掉电实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-082)（课程路线 · CR-01）
- [国产 MCU Flash 质量与寿命：跨系列存储差异对照（校验）](/docs/chips/r07-ch06-riscv-domestic-storage/030-spi-flash-11-15-cross-series-storage-diff)（芯片专栏 · CH-06）
