---
category: hardware
description: 坏块扫描与标记的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-089）。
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
- topic/partition
- partition
- platform/bench
- new
title: 坏块扫描与标记：存储测试点与仪器探头（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 坏块扫描与标记：存储测试点与仪器探头（双分区）

> 结论（R07-HW-09-089）：坏块扫描与标记 的 存储测试点与仪器探头 先把 tb_la_sample_rate 复位值与 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-09-089 索引：storage-testpoint-probe；存储测试点与仪器探头；双分区；坏块扫描与标记；tb_la_sample_rate；tb_current_range；measure_spi_timing；export_csv；CH2/SCK；CH3_falling；trigger_missed；88bd17905709；校验 c8543439314a86de6b49b8fc；指纹 5e1efd42dbe3e7713d8b1863。 0xc8543439314a86de6b49b8fc 0x5e1efd42dbe3e7713d8b1863 0x88bd17905709 0xc8543439314a88bd17。

## 知识点 1：存储测试点与仪器探头落点：坏块扫描与标记判定口径（R07-HW-09-089）

坏块扫描与标记 的 存储测试点与仪器探头 在 R07-HW-09-089 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。按 R07-HW-09-089 的记录，坏块扫描与标记 的 存储测试点与仪器探头，要求 CH2/SCK 波形与 CH3_falling 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-09-089；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 同时成立（R07-HW-09-089）。

- R07-HW-09-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 2 MB SPI NAND，页 256 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-089 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：存储测试点与仪器探头与tb_current_range（R07-HW-09-089）

在 R07-HW-09-089 中，坏块扫描与标记 的 trigger_missed 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-HW-09-089 针对 坏块扫描与标记 的 存储测试点与仪器探头，先查 tb_current_range 状态位与 trigger_missed 的触发条件，记录恢复时间与损失数据范围。

- R07-HW-09-089 的故障与错误索引：

| 症状/错误线索（R07-HW-09-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-089 的边界测试覆盖 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-089）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：测量记录：存储测试点与仪器探头在坏块扫描与标记上的表现（R07-HW-09-089）

对 坏块扫描与标记 的 存储测试点与仪器探头，R07-HW-09-089，对 坏块扫描与标记 做空载与带载 A/B 对照，结果对着 tb_current_range 与 CH3_falling 计数解释。R07-HW-09-089 处理 坏块扫描与标记 的 存储测试点与仪器探头 时，同时记录 CH2/SCK 波形与 tb_la_sample_rate 读回，测量时长不少于 30 min。

- R07-HW-09-089 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-089 的数值口径为 calculated，在 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_current_range。

## 知识点 4：存储测试点与仪器探头实操：坏块扫描与标记接线与初始化（R07-HW-09-089）

R07-HW-09-089 面向 坏块扫描与标记 的 存储测试点与仪器探头，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。执行 坏块扫描与标记 的 存储测试点与仪器探头 时，R07-HW-09-089 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-HW-09-089）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-089 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R07-HW-09-089 记录 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-089）。

- 主代码示例（R07-HW-09-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-089 | 坏块扫描与标记 | 存储测试点与仪器探头 | 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH2/SCK irq=CH3_falling；measure_spi_timing / export_csv
echo "case=R07-HW-09-089 bench topic=spi-flash cap_kb=2048 page_b=256 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-089", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-089 台架/跟踪检查：坏块扫描与标记 / 存储测试点与仪器探头
# 期望：2 MB、页 256 B、66 MHz、擦 600 ms、100000 次；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 sample_rate_overflow，再记录 2 MB SPI NAND，页 256 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-09-089 batch=HW-09 topic=spi-flash pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-089：双分区 验证中 坏块扫描与标记 触发“trigger_missed”；现场先量 3.3 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次。

## 知识点 5：坏块扫描与标记的双分区版本差异与兼容（R07-HW-09-089）

就 坏块扫描与标记 的 存储测试点与仪器探头 而言，R07-HW-09-089，比较不同介质在容量、寿命与成本上的取舍，兼容 trigger_missed 的错误处理语义。在 R07-HW-09-089 的资源预算中，坏块扫描与标记 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-09-089 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-089 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-09-089）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：坏块扫描与标记原理：存储测试点与仪器探头与tb_current_range（R07-HW-09-089）

R07-HW-09-089 面向 坏块扫描与标记 的 存储测试点与仪器探头，从 tb_la_sample_rate 与 tb_current_range 的状态位入手，这样能解释 trigger_missed 的出现条件。逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%；因此在 R07-HW-09-089 中检查 坏块扫描与标记 时，CH2/SCK 的外部条件与 tb_la_sample_rate 状态必须一起核对。

- 平台事实（R07-HW-09-089）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-089）：坏块扫描与标记 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-089）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-09-089 的公式口径按 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-089 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-089） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-089 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-089） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：存储测试点与仪器探头最终检查：坏块扫描与标记（R07-HW-09-089）

按 R07-HW-09-089 的记录，坏块扫描与标记 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。对 坏块扫描与标记 的 存储测试点与仪器探头 做复盘，R07-HW-09-089 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-09-089 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-089 已归档。
- [ ] 核对 R07-HW-09-089 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-089 的 2 MB、页 256 B、66 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-09-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-089）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-089）

> 以下链接把 R07-HW-09-089 中的 坏块扫描与标记 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（冷启动）](/docs/software/r07-sw06-storage-reliability/101-filesystem-12-03-flash-driver-jedec)（软件编程 · SW-06）
- [深化：l3 Arduino 存储专题：页/扇区/块边界实验（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-096)（课程路线 · CR-01）
- [nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch04-nrf-storage/035-ota-06-12-qspi-xip-map)（芯片专栏 · CH-04）
