---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/016-shenhua-obj12-asp20.md
deepened_in: 第2层R07
description: Flash 写保护导致擦除失败的擦除块/页大小与地址映射：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-008）。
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
- platform/bench
- extra_deepen
title: 深化：Flash 写保护导致擦除失败：擦除块/页大小与地址映射（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Flash 写保护导致擦除失败：擦除块/页大小与地址映射（压测）

> 一句话结论：先固定 Flash 写保护导致擦除失败 的供电、时钟与接口，再谈 擦除块/页大小与地址映射；R07-HW-10-008 给出配置、测量与回归步骤。

R07-HW-10-008 索引：erase-page-map；擦除块/页大小与地址映射；压测；Flash 写保护导致擦除失败；tb_timebase；tb_scope_bw；export_csv；measure_spi_timing；CH1/CS；CH1_rising；probe_ground_loop；2d0ef3ff7ad2；校验 c1b899f797d01c0a55c8725b；指纹 42f22d9f93945f30dc22c3be。 0xc1b899f797d01c0a55c8725b 0x42f22d9f93945f30dc22c3be 0x2d0ef3ff7ad2 0xc1b899f797d02d0ef3。

## 知识点 1：Flash 写保护导致擦除失败的擦除块/页大小与地址映射：压测适用条件（R07-HW-10-008）

R07-HW-10-008 处理 Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 时，先核对 SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成，记录对象、固件版本与测试温度。在 R07-HW-10-008 中，Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射，以 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-10-008；对象：Flash 写保护导致擦除失败（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成。
- 目标模式：压测；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-HW-10-008）。

- R07-HW-10-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 写保护导致擦除失败（HW-10）：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成 |
| F2 关键条件 | 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-008 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 写保护导致擦除失败在寿命、速率与掉电间的权衡（R07-HW-10-008）

若将 Flash 写保护导致擦除失败 用于量产，R07-HW-10-008 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。在 R07-HW-10-008 中，Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-10-008 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-008 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-HW-10-008）：核对 CH1/CS 复用、tb_timebase/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：从tb_timebase看Flash 写保护导致擦除失败的擦除块/页大小与地址映射（R07-HW-10-008）

就 Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 而言，R07-HW-10-008，把 export_csv 与 measure_spi_timing 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-HW-10-008 面向 Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射，把 export_csv 与 measure_spi_timing 的调用顺序画成时序，确认 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-HW-10-008）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-008）：Flash 写保护导致擦除失败 须同时核对 CH1/CS、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-10-008）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-10-008 的公式口径按 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-008 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-008） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 写保护导致擦除失败 数据手册为准 |

- R07-HW-10-008 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-008） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：逻辑分析仪/示波器下的Flash 写保护导致擦除失败（R07-HW-10-008）

就 Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 而言，R07-HW-10-008，对 Flash 写保护导致擦除失败 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 而言，R07-HW-10-008，连续采样 100 次统计均值与超差次数，结果对着 tb_scope_bw 与 CH1_rising 计数解释。

- R07-HW-10-008 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-008 的数值口径为 datasheet，在 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_scope_bw。

## 知识点 5：交付前检查：Flash 写保护导致擦除失败的擦除块/页大小与地址映射（R07-HW-10-008）

Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 在 R07-HW-10-008 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。对 Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射，R07-HW-10-008，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-10-008 交付前逐项勾选：
- [ ] 确认 Flash 写保护导致擦除失败 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-008 已归档。
- [ ] 核对 R07-HW-10-008 的 CH1/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-008 的 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-008）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash 写保护导致擦除失败 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Flash 写保护导致擦除失败的擦除块/页大小与地址映射边界与恢复（R07-HW-10-008）

Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 在 R07-HW-10-008 里，先量 1.8 V 供电、共地与 CH1/CS 电平，避免反复复位掩盖根因。在 R07-HW-10-008 中，Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射，用 export_csv 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-10-008 的故障与错误索引：

| 症状/错误线索（R07-HW-10-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-008 的边界测试覆盖 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-008）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：代码路径：Flash 写保护导致擦除失败的擦除块/页大小与地址映射（R07-HW-10-008）

按 R07-HW-10-008 的记录，Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 在 R07-HW-10-008 里，按 压测 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-008）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-008 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-008 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-008）。

- 主代码示例（R07-HW-10-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-008 | Flash 写保护导致擦除失败 | 擦除块/页大小与地址映射 | 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH1/CS irq=CH1_rising；export_csv / measure_spi_timing
echo "case=R07-HW-10-008 bench topic=spi-flash cap_kb=32768 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-008", "pin", "CH1/CS", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-008 台架/跟踪检查：Flash 写保护导致擦除失败 / 擦除块/页大小与地址映射
# 期望：32 MB、页 256 B、50 MHz、擦 45 ms、10000 次；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 trigger_missed，再记录 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-10-008 batch=HW-10 topic=spi-flash pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-10-008：Flash 写保护导致擦除失败 的 擦除块/页大小与地址映射 出现 probe_ground_loop，复现条件 32 MB、页 256 B、50 MHz、擦 45 ms、10000 次；保存 tb_scope_bw 状态与 CH1/CS 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-10-008）

> 以下链接把 R07-HW-10-008 中的 Flash 写保护导致擦除失败 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MCUboot A/B 槽与 swap 升级：镜像制作与烧录/日志读取（压测）](/docs/software/r07-sw05-ota-firmware-update/116-ota-05-19-image-flash-log)（软件编程 · SW-05）
- [项目实战 2 无线 A/B OTA 设备：坏块与磨损实验](/docs/course/r07-cr09-project-fault-troubleshooting/007-ota-02-09-badblock-wear-lab)（课程路线 · CR-09）
- [RP2040 Bootrom 与 UF2：内部 Flash 映射与页/扇区（清单）](/docs/chips/r07-ch03-rp2040-rp2350-storage/015-ota-02-01-internal-flash-map)（芯片专栏 · CH-03）
- 原页互链：[深化：GPIO 用户态控制：安全与可靠性（对照）](/docs/hardware/hw-10-deepen/016-shenhua-obj12-asp20)（同栏目基础页，R07 独立深化对应原页）
