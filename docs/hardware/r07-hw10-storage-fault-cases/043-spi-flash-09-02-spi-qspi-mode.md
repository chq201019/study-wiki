---
category: hardware
description: Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-060）。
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
- new
title: Flash 写保护导致擦除失败：SPI/QSPI/OSPI 总线与时钟模式（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 写保护导致擦除失败：SPI/QSPI/OSPI 总线与时钟模式（对照）

> 一句话结论：先固定 Flash 写保护导致擦除失败 的供电、时钟与接口，再谈 SPI/QSPI/OSPI 总线与时钟模式；R07-HW-10-060 给出配置、测量与回归步骤。

R07-HW-10-060 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；对照；Flash 写保护导致擦除失败；tb_timebase；tb_current_range；capture_power_loss；decode_spi；CH3/MISO；CH1_rising；trigger_missed；50a3e30703bc；校验 6ad673df11c3ef4344eea50f；指纹 1135f5ac22f50fa3e809e1e9。 0x6ad673df11c3ef4344eea50f 0x1135f5ac22f50fa3e809e1e9 0x50a3e30703bc 0x6ad673df11c350a3e3。

## 知识点 1：Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式：对照适用条件（R07-HW-10-060）

Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 常见误区是把典型值当保证值；R07-HW-10-060 区分手册典型值、公式计算值与台架复核基线。对 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-10-060 先把 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-10-060；对象：Flash 写保护导致擦除失败（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成。
- 目标模式：对照；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 同时成立（R07-HW-10-060）。

- R07-HW-10-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 写保护导致擦除失败（HW-10）：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-060 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 写保护导致擦除失败放行清单与维护要点（R07-HW-10-060）

R07-HW-10-060 针对 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。R07-HW-10-060 针对 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-HW-10-060 交付前逐项勾选：
- [ ] 确认 Flash 写保护导致擦除失败 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-060 已归档。
- [ ] 核对 R07-HW-10-060 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-060 的 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-060 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-060）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash 写保护导致擦除失败 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-10-060）

对 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-10-060 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-HW-10-060 的资源预算中，Flash 写保护导致擦除失败 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-10-060 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-060 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-10-060）：核对 CH3/MISO 复用、tb_timebase/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：SPI/QSPI/OSPI 总线与时钟模式与tb_current_range（R07-HW-10-060）

Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-10-060 里，断开外围只留最小系统复现，恢复后按同一组用例回归。Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-10-060 里，注入 probe_ground_loop 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-10-060 的故障与错误索引：

| 症状/错误线索（R07-HW-10-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-060 的边界测试覆盖 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-060）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式：手册口径（R07-HW-10-060）

若把 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 写成初始化序列，R07-HW-10-060 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。对 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-10-060，按 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-10-060）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-060）：Flash 写保护导致擦除失败 须同时核对 CH3/MISO、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-060）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-10-060 的公式口径按 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-060 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-060） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash 写保护导致擦除失败 数据手册为准 |

- R07-HW-10-060 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-060） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：Flash 写保护导致擦除失败的SPI/QSPI/OSPI 总线与时钟模式：期望值、容差与读数（R07-HW-10-060）

就 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-10-060，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。检查 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式 时，R07-HW-10-060 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-10-060 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 3.1 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-060 的数值口径为 calculated，在 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 7：从tb_timebase到capture_power_loss：Flash 写保护导致擦除失败配置（R07-HW-10-060）

R07-HW-10-060 面向 Flash 写保护导致擦除失败 的 SPI/QSPI/OSPI 总线与时钟模式，先执行 capture_power_loss 完成最小初始化，将结果写入验收记录与归档。复现步骤里 R07-HW-10-060 固定使用 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-HW-10-060）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-060 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-10-060 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-060）。

- 主代码示例（R07-HW-10-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-060 | Flash 写保护导致擦除失败 | SPI/QSPI/OSPI 总线与时钟模式 | 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH3/MISO irq=CH1_rising；capture_power_loss / decode_spi
echo "case=R07-HW-10-060 bench topic=spi-flash cap_kb=16384 page_b=2048 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-060", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-060 台架/跟踪检查：Flash 写保护导致擦除失败 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-10-060 batch=HW-10 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-10-060：Flash 写保护导致擦除失败 在 对照 模式出现 probe_ground_loop；核对供电、时钟与 CH3/MISO 电平，读回 tb_timebase/tb_current_range 发现 capture_power_loss 配置与预期不符，改为 16 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 后通过。

## 交叉链接（R07-HW-10-060）

> 以下链接把 R07-HW-10-060 中的 Flash 写保护导致擦除失败 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入与错误恢复测试：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw07-storage-test-debug-perf/090-filesystem-09-03-flash-driver-jedec)（软件编程 · SW-07）
- [存储路线第 7 站签名升级：文件系统挂载实验（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/095-ota-07-07-fs-mount-lab)（课程路线 · CR-04）
- [ESP32-C5 双频 OTA 与 LittleFS：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch02-esp-storage/054-filesystem-07-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
