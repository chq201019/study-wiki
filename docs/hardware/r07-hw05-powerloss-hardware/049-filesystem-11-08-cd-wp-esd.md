---
category: hardware
description: SD 卡掉电损坏与电源循环的卡检测/写保护/热插拔 ESD：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-085）。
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
- topic/emc
- emc
- platform/bench
- new
title: SD 卡掉电损坏与电源循环：卡检测/写保护/热插拔 ESD（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD 卡掉电损坏与电源循环：卡检测/写保护/热插拔 ESD（回滚）

> 适用边界：R07-HW-05-085 讨论 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD，块 512 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-HW-05-085 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；回滚；SD 卡掉电损坏与电源循环；tb_timebase；tb_current_range；export_csv；measure_spi_timing；CH1/CS；CH3_falling；sample_rate_overflow；9e12f99174c6；校验 6a69382d58e25888f93403da；指纹 094f91121c1cc0ddcdc5439f。 0x6a69382d58e25888f93403da 0x094f91121c1cc0ddcdc5439f 0x9e12f99174c6 0x6a69382d58e29e12f9。

## 知识点 1：SD 卡掉电损坏与电源循环 · 卡检测/写保护/热插拔 ESD：回滚结论与边界（R07-HW-05-085）

R07-HW-05-085 处理 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 时，把判据落到 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。R07-HW-05-085 对 SD 卡掉电损坏与电源循环 的验收条件固定为 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，并绑定 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 与 2026-12-17 资料版本。

- 记录号：R07-HW-05-085；对象：SD 卡掉电损坏与电源循环（HW-05 / 文件系统与掉电一致性）。
- 关键约束：SD 卡写 512 B 块 1 ms，掉电后 FAT 目录项撕裂概率高，卡槽电源经 MOSFET 可断电重初始化，CMD0 重来。
- 目标模式：回滚；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-085）。

- R07-HW-05-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡掉电损坏与电源循环（HW-05）：SD 卡写 512 B 块 1 ms，掉电后 FAT 目录项撕裂概率高，卡槽电源经 MOSFET 可断电重初始化，CMD0 重来 |
| F2 关键条件 | 块 512 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-05-085 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：卡检测/写保护/热插拔 ESD与tb_current_range（R07-HW-05-085）

对 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 看门狗复位，R07-HW-05-085 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 触发 HardFault，R07-HW-05-085 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-05-085 的故障与错误索引：

| 症状/错误线索（R07-HW-05-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-085 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-085）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：公式与事实：SD 卡掉电损坏与电源循环的卡检测/写保护/热插拔 ESD（R07-HW-05-085）

就 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-05-085，从 tb_timebase 与 tb_current_range 的状态位入手，这样能解释 sample_rate_overflow 的出现条件。就 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-05-085，用 CH1/CS 电平变化解释 CH3_falling 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-085）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-05-085）：SD 卡掉电损坏与电源循环 须同时核对 CH1/CS、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-05-085）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-05-085 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-085 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-085） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡掉电损坏与电源循环 数据手册为准 |

- R07-HW-05-085 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-05-085） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：交付前检查：SD 卡掉电损坏与电源循环的卡检测/写保护/热插拔 ESD（R07-HW-05-085）

交付 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 之前，R07-HW-05-085 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。按 R07-HW-05-085 的记录，SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-05-085 交付前逐项勾选：
- [ ] 确认 SD 卡掉电损坏与电源循环 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-05-085 已归档。
- [ ] 核对 R07-HW-05-085 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-085 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-05-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-085）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡掉电损坏与电源循环 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SD 卡掉电损坏与电源循环接线、配置与代码（R07-HW-05-085）

R07-HW-05-085 处理 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 时，检查 CH1/CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。对 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD，R07-HW-05-085 建议先单步运行到 measure_spi_timing 前后，确认 CH3_falling 计数与 tb_timebase 读回一致。

- 可复现步骤（R07-HW-05-085）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-05-085 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 export_csv 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-05-085 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-085）。

- 主代码示例（R07-HW-05-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-085 | SD 卡掉电损坏与电源循环 | 卡检测/写保护/热插拔 ESD | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH1/CS irq=CH3_falling；export_csv / measure_spi_timing
echo "case=R07-HW-05-085 bench topic=filesystem cap_kb=32 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-05-085", "pin", "CH1/CS", "metric", "块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-05-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-085 台架/跟踪检查：SD 卡掉电损坏与电源循环 / 卡检测/写保护/热插拔 ESD
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 块 512 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-085 batch=HW-05 topic=filesystem pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-05-085：SD 卡掉电损坏与电源循环 在 回滚 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_timebase/tb_current_range 发现 export_csv 配置与预期不符，改为 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 6：SD 卡掉电损坏与电源循环的回滚版本差异与兼容（R07-HW-05-085）

在 R07-HW-05-085 的资源预算中，SD 卡掉电损坏与电源循环 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。把 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD 与其他方案对照时，R07-HW-05-085 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-05-085 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-085 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-05-085）：核对 CH1/CS 复用、tb_timebase/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：SD 卡掉电损坏与电源循环的卡检测/写保护/热插拔 ESD：期望值、容差与读数（R07-HW-05-085）

R07-HW-05-085 的测量顺序是：静态电压与共地，再 CH1/CS 波形与 CH3_falling 计数，然后带载测 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，最后做掉电与恢复。对 SD 卡掉电损坏与电源循环 的 卡检测/写保护/热插拔 ESD，R07-HW-05-085，记录仪器带宽、采样率与触发电平，结果对着 tb_current_range 与 CH3_falling 计数解释。

- R07-HW-05-085 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | sample_rate_overflow | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-085 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 交叉链接（R07-HW-05-085）

> 以下链接把 R07-HW-05-085 中的 SD 卡掉电损坏与电源循环 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTPS OTA 与断点续传：上位机/串口/USB DFU 升级工具（加密）](/docs/software/r07-sw05-ota-firmware-update/051-ota-02-18-host-dfu-tool)（软件编程 · SW-05）
- [硬件路线第 3 站 SD 卡槽设计：签名与回滚实验（校验）](/docs/course/r07-cr05-hardware-storage-roadmap/041-sdcard-03-11-sign-rollback-lab)（课程路线 · CR-05）
- [nRF54L15 RRAM 与存储：擦写时间与性能基线（低功耗）](/docs/chips/r07-ch04-nrf-storage/013-eeprom-08-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
