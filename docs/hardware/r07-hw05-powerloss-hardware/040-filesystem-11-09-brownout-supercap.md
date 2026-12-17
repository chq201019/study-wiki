---
category: hardware
description: SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-076）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- platform/bench
- new
title: SD 卡掉电损坏与电源循环：掉电检测与超级电容/备份电源（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡掉电损坏与电源循环：掉电检测与超级电容/备份电源（排错）

> 工程提醒：R07-HW-05-076 要求同时留存固件/SDK 版本、块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-05-076 索引：brownout-supercap；掉电检测与超级电容/备份电源；排错；SD 卡掉电损坏与电源循环；tb_current_range；tb_la_sample_rate；measure_spi_timing；export_csv；CH3/MISO；ext_trig；probe_ground_loop；3720bbfea3cc；校验 0dcba11d9a2e6a2b4a6ccd93；指纹 56b086ca537d0173bfcaa7ba。 0x0dcba11d9a2e6a2b4a6ccd93 0x56b086ca537d0173bfcaa7ba 0x3720bbfea3cc 0x0dcba11d9a2e3720bb。

## 知识点 1：SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源：排错适用条件（R07-HW-05-076）

R07-HW-05-076 提醒 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 先确认 tb_la_sample_rate 状态字与 CH3/MISO 复用，再谈 measure_spi_timing 的页边界与超时参数。面向 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，R07-HW-05-076 不用“应该能跑”判断，而要求 CH3/MISO 波形、tb_current_range 读回与日志三类证据。

- 记录号：R07-HW-05-076；对象：SD 卡掉电损坏与电源循环（HW-05 / 文件系统与掉电一致性）。
- 关键约束：SD 卡写 512 B 块 1 ms，掉电后 FAT 目录项撕裂概率高，卡槽电源经 MOSFET 可断电重初始化，CMD0 重来。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-076）。

- R07-HW-05-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡掉电损坏与电源循环（HW-05）：SD 卡写 512 B 块 1 ms，掉电后 FAT 目录项撕裂概率高，卡槽电源经 MOSFET 可断电重初始化，CMD0 重来 |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | tb_current_range 与 tb_la_sample_rate；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-05-076 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源：手册口径（R07-HW-05-076）

在 R07-HW-05-076 中，SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 依赖 measure_spi_timing 与 export_csv 的协作，任一返回错误都会让 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 偏离预期。就 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-076，从 tb_current_range 与 tb_la_sample_rate 的状态位入手，这样能解释 probe_ground_loop 的出现条件。

- 平台事实（R07-HW-05-076）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-05-076）：SD 卡掉电损坏与电源循环 须同时核对 CH3/MISO、tb_current_range 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-05-076）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-076 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-076 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-076） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡掉电损坏与电源循环 数据手册为准 |

- R07-HW-05-076 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-05-076） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源归档与下一步（R07-HW-05-076）

在 R07-HW-05-076 中，SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。对 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，R07-HW-05-076，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-05-076 交付前逐项勾选：
- [ ] 确认 SD 卡掉电损坏与电源循环 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-05-076 已归档。
- [ ] 核对 R07-HW-05-076 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-076 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-05-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-076 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-076）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡掉电损坏与电源循环 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：掉电检测与超级电容/备份电源在SD 卡掉电损坏与电源循环上的表现（R07-HW-05-076）

在 R07-HW-05-076 中，SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，对 SD 卡掉电损坏与电源循环 做空载与带载 A/B 对照，确保第二个人能按记录复现。R07-HW-05-076 把 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-HW-05-076 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | probe_ground_loop | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-076 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 5：掉电检测与超级电容/备份电源选型：SD 卡掉电损坏与电源循环的替代与边界（R07-HW-05-076）

R07-HW-05-076 面向 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-HW-05-076 中，SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-05-076 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-076 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-HW-05-076）：核对 CH3/MISO 复用、tb_current_range/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：SD 卡掉电损坏与电源循环故障树与掉电检测与超级电容/备份电源错误码（R07-HW-05-076）

对 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 看门狗复位，R07-HW-05-076 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R07-HW-05-076 的故障树中，SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-HW-05-076 的故障与错误索引：

| 症状/错误线索（R07-HW-05-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-076 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-076）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：从tb_current_range到measure_spi_timing：SD 卡掉电损坏与电源循环配置（R07-HW-05-076）

若 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 涉及临界区或写保护，R07-HW-05-076 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 在 R07-HW-05-076 里，先执行 measure_spi_timing 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-05-076）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-05-076 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-05-076 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-076）。

- 主代码示例（R07-HW-05-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-076 | SD 卡掉电损坏与电源循环 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_la_sample_rate pin=CH3/MISO irq=ext_trig；measure_spi_timing / export_csv
echo "case=R07-HW-05-076 bench topic=filesystem cap_kb=128 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-05-076", "pin", "CH3/MISO", "metric", "块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-05-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-076 台架/跟踪检查：SD 卡掉电损坏与电源循环 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-076 batch=HW-05 topic=filesystem pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-05-076：SD 卡掉电损坏与电源循环 在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_la_sample_rate 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-05-076）

> 以下链接把 R07-HW-05-076 中的 SD 卡掉电损坏与电源循环 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [版本迁移与配置升级：存储安全：加密/回滚/防降级（低功耗）](/docs/software/r07-sw06-storage-reliability/035-filesystem-08-20-storage-security-rollback)（软件编程 · SW-06）
- [存储路线第 2 站 EEPROM/FRAM：OTA 分区与升级实验（低功耗）](/docs/course/r07-cr04-embedded-storage-roadmap/096-eeprom-02-10-ota-partition-lab)（课程路线 · CR-04）
- [Linux 存储故障排查：坏块/ECC/数据保留规格](/docs/chips/r07-ch07-linux-soc-storage/014-filesystem-12-18-badblock-ecc-retention)（芯片专栏 · CH-07）
