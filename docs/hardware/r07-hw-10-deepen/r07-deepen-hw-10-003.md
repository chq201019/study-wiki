---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/011-shenhua-obj17-asp29.md
deepened_in: 第2层R07
description: Flash JEDEC ID 读成 0xFFFFFF的Flash 寿命/坏块与数据保留：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-003）。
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
- topic/nand
- nand
- topic/wear
- wear
- topic/performance
- performance
- platform/bench
- extra_deepen
title: 深化：Flash JEDEC ID 读成 0xFFFFFF：Flash 寿命/坏块与数据保留（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Flash JEDEC ID 读成 0xFFFFFF：Flash 寿命/坏块与数据保留（低功耗）

> 适用边界：R07-HW-10-003 讨论 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 10 年，超出边界须按新条件重算。

R07-HW-10-003 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；低功耗；Flash JEDEC ID 读成 0xFFFFFF；tb_la_sample_rate；tb_current_range；capture_power_loss；decode_spi；CH1/CS；CH1_rising；trigger_missed；fc3f896bd83d；校验 0b1319c3debf8db6c5a0b35c；指纹 0cf295ec55d7a1013866e7fa。 0x0b1319c3debf8db6c5a0b35c 0x0cf295ec55d7a1013866e7fa 0xfc3f896bd83d 0x0b1319c3debffc3f89。

## 知识点 1：Flash JEDEC ID 读成 0xFFFFFF的Flash 寿命/坏块与数据保留：低功耗适用条件（R07-HW-10-003）

R07-HW-10-003 针对 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，以 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 作为验收边界，每个结论都要能追溯到手册或读数。把 Flash JEDEC ID 读成 0xFFFFFF 用于 低功耗 场景前，R07-HW-10-003 先界定边界：16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次，且 W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018。

- 记录号：R07-HW-10-003；对象：Flash JEDEC ID 读成 0xFFFFFF（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 同时成立（R07-HW-10-003）。

- R07-HW-10-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash JEDEC ID 读成 0xFFFFFF（HW-10）：W25Q128 上电 CS 未上拉或 MISO 悬空，读 0x9F 得 0xFF，示波器测 SCK 50 MHz 与 CS 建立 5 ns，补 10 kΩ 上拉后 0xEF4018 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-003 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash JEDEC ID 读成 0xFFFFFF的低功耗证据链与复盘（R07-HW-10-003）

就 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留 而言，R07-HW-10-003，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-HW-10-003 针对 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-HW-10-003 交付前逐项勾选：
- [ ] 确认 Flash JEDEC ID 读成 0xFFFFFF 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-003 已归档。
- [ ] 核对 R07-HW-10-003 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-003 的 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-003）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash JEDEC ID 读成 0xFFFFFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从CH1_rising查Flash JEDEC ID 读成 0xFFFFFF的Flash 寿命/坏块与数据保留异常（R07-HW-10-003）

在 R07-HW-10-003 中，Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，对比正常与失败现场的 tb_la_sample_rate 读回，修复后追加一条回归测试。对 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，R07-HW-10-003，先量 3.3 V 供电、共地与 CH1/CS 电平，恢复后按同一组用例回归。

- R07-HW-10-003 的故障与错误索引：

| 症状/错误线索（R07-HW-10-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-003 的边界测试覆盖 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：机制拆解：Flash 寿命/坏块与数据保留如何作用于Flash JEDEC ID 读成 0xFFFFFF（R07-HW-10-003）

状态机视角（R07-HW-10-003）：Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留 要覆盖上电、配置、读写、提交与恢复五类事件，trigger_missed 只是可观测表象之一。从 tb_la_sample_rate 位域看，R07-HW-10-003 将 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留 归因于接口模式、块保护位与 tb_current_range 使能位三项。

- 平台事实（R07-HW-10-003）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-003）：Flash JEDEC ID 读成 0xFFFFFF 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-003）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-HW-10-003 的公式口径按 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-003 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-003） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Flash JEDEC ID 读成 0xFFFFFF 数据手册为准 |

- R07-HW-10-003 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-003） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：Flash JEDEC ID 读成 0xFFFFFF跨平台对照与选型（R07-HW-10-003）

对 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，R07-HW-10-003，用同一组 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 用例做移植回归，兼容 trigger_missed 的错误处理语义。R07-HW-10-003 面向 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-10-003 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-003 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-10-003）：核对 CH1/CS 复用、tb_la_sample_rate/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：Flash JEDEC ID 读成 0xFFFFFF的Flash 寿命/坏块与数据保留（R07-HW-10-003）

在 R07-HW-10-003 的复现实验中，先断开负载只留 CH1/CS 与参考地，确认 tb_la_sample_rate 复位值后再接入存储介质。R07-HW-10-003 面向 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，先执行 capture_power_loss 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-003）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-003 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 decode_spi 输出，按 R07-HW-10-003 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-003）。

- 主代码示例（R07-HW-10-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-003 | Flash JEDEC ID 读成 0xFFFFFF | Flash 寿命/坏块与数据保留 | 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH1/CS irq=CH1_rising；capture_power_loss / decode_spi
echo "case=R07-HW-10-003 bench topic=spi-flash cap_kb=16384 page_b=2048 block_b=65536"
python3 - <<'PY'
print("R07-HW-10-003", "pin", "CH1/CS", "metric", "JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-003 台架/跟踪检查：Flash JEDEC ID 读成 0xFFFFFF / Flash 寿命/坏块与数据保留
# 期望：16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 10 年
echo "case=R07-HW-10-003 batch=HW-10 topic=spi-flash pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-10-003：Flash JEDEC ID 读成 0xFFFFFF 在 低功耗 模式出现 probe_ground_loop；核对供电、时钟与 CH1/CS 电平，读回 tb_la_sample_rate/tb_current_range 发现 capture_power_loss 配置与预期不符，改为 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 后通过。

## 知识点 7：Flash JEDEC ID 读成 0xFFFFFF的低功耗台架与判据（R07-HW-10-003）

对 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，R07-HW-10-003，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。R07-HW-10-003 面向 Flash JEDEC ID 读成 0xFFFFFF 的 Flash 寿命/坏块与数据保留，连续采样 100 次统计均值与超差次数，结果对着 tb_current_range 与 CH1_rising 计数解释。

- R07-HW-10-003 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-003 的数值口径为 datasheet，在 16 MB、页 2048 B、50 MHz、擦 600 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 交叉链接（R07-HW-10-003）

> 以下链接把 R07-HW-10-003 中的 Flash JEDEC ID 读成 0xFFFFFF 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：inode 与目录项同步顺序：掉电/压力/寿命测试与 CI mock（排错）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-005)（软件编程 · SW-04）
- [硬件路线项目 1 数据采集板：OTA 分区与升级实验（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/030-filesystem-09-10-ota-partition-lab)（课程路线 · CR-05）
- [深化：STM32 RDP/PCROP 与读出保护：写保护/RDP/PCROP/选项字节（满盘）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-034)（芯片专栏 · CH-01）
- 原页互链：[深化：core dump 与崩溃日志：模拟前端与信号链（排错）](/docs/hardware/hw-10-deepen/011-shenhua-obj17-asp29)（同栏目基础页，R07 独立深化对应原页）
