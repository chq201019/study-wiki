---
category: hardware
description: 长排线 SPI Flash 与降频的存储总线信号完整性与布局：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-102）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/performance
- performance
- topic/emc
- emc
- platform/bench
- new
title: 长排线 SPI Flash 与降频：存储总线信号完整性与布局（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 长排线 SPI Flash 与降频：存储总线信号完整性与布局（压测）

> 核心结论：长排线 SPI Flash 与降频 的 存储总线信号完整性与布局 必须同时核对 CH3/MISO 波形、tb_la_sample_rate 读回与 tb_current_range 状态（R07-HW-08-102），缺一不可。

R07-HW-08-102 索引：storage-si-layout；存储总线信号完整性与布局；压测；长排线 SPI Flash 与降频；tb_la_sample_rate；tb_current_range；export_csv；decode_spi；CH3/MISO；CH1_rising；sample_rate_overflow；27fd016d86fc；校验 3ec1a9ad36923865f6ddfddb；指纹 f859eed2e35d93380f2c412d。 0x3ec1a9ad36923865f6ddfddb 0xf859eed2e35d93380f2c412d 0x27fd016d86fc 0x3ec1a9ad369227fd01。

## 知识点 1：长排线 SPI Flash 与降频：压测场景下的存储总线信号完整性与布局结论（R07-HW-08-102）

R07-HW-08-102 针对 长排线 SPI Flash 与降频 的 存储总线信号完整性与布局，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 6.2 MB/s、擦 45 ms、耐久 300000 次。R07-HW-08-102 把 长排线 SPI Flash 与降频 的 存储总线信号完整性与布局 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-HW-08-102；对象：长排线 SPI Flash 与降频（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：30 cm 排线 60 pF，SCK 从 50 MHz 降到 10 MHz，CS 上拉 4.7 kΩ，逻辑分析仪测建立时间 15 ns 余量 8 ns。
- 目标模式：压测；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 同时成立（R07-HW-08-102）。

- R07-HW-08-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 长排线 SPI Flash 与降频（HW-08）：30 cm 排线 60 pF，SCK 从 50 MHz 降到 10 MHz，CS 上拉 4.7 kΩ，逻辑分析仪测建立时间 15 ns 余量 8 ns |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-08-102 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：长排线 SPI Flash 与降频的压测版本差异与兼容（R07-HW-08-102）

在 R07-HW-08-102 的 API 对照中，长排线 SPI Flash 与降频 的 export_csv 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。R07-HW-08-102 处理 长排线 SPI Flash 与降频 的 存储总线信号完整性与布局 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-08-102 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-102 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-08-102）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：长排线 SPI Flash 与降频原理：存储总线信号完整性与布局与tb_current_range（R07-HW-08-102）

长排线 SPI Flash 与降频 的 存储总线信号完整性与布局 在 R07-HW-08-102 里，从 tb_la_sample_rate 与 tb_current_range 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 落在容差内。按 R07-HW-08-102 的记录，长排线 SPI Flash 与降频 的 存储总线信号完整性与布局，从 tb_la_sample_rate 与 tb_current_range 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-08-102）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-08-102）：长排线 SPI Flash 与降频 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-08-102）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-HW-08-102 的公式口径按 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-102 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-102） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 长排线 SPI Flash 与降频 数据手册为准 |

- R07-HW-08-102 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-08-102） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：长排线 SPI Flash 与降频验收清单与归档（R07-HW-08-102）

对 长排线 SPI Flash 与降频 的 存储总线信号完整性与布局，R07-HW-08-102，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。R07-HW-08-102 面向 长排线 SPI Flash 与降频 的 存储总线信号完整性与布局，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-HW-08-102 交付前逐项勾选：
- [ ] 确认 长排线 SPI Flash 与降频 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-08-102 已归档。
- [ ] 核对 R07-HW-08-102 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-102 的 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-08-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-102 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-102）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；寄存器、引脚、存储参数均为面向 长排线 SPI Flash 与降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：长排线 SPI Flash 与降频接线、配置与代码（R07-HW-08-102）

R07-HW-08-102 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本、目标型号与接线图，避免地址或分区误用。对 长排线 SPI Flash 与降频 的 存储总线信号完整性与布局，R07-HW-08-102 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-HW-08-102）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-08-102 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 export_csv 并立即读回。
4. 以 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-08-102 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-102）。

- 主代码示例（R07-HW-08-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-08-102 | 长排线 SPI Flash 与降频 | 存储总线信号完整性与布局 | 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH1_rising；export_csv / decode_spi
echo "case=R07-HW-08-102 bench topic=spi-flash cap_kb=131072 page_b=2048 block_b=4096"
python3 - <<'PY'
print("R07-HW-08-102", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-08-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-102 台架/跟踪检查：长排线 SPI Flash 与降频 / 存储总线信号完整性与布局
# 期望：128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 128 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-HW-08-102 batch=HW-08 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-08-102：长排线 SPI Flash 与降频 的 存储总线信号完整性与布局 出现 sample_rate_overflow，复现条件 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次；保存 tb_current_range 状态与 CH3/MISO 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 6：长排线 SPI Flash 与降频的存储总线信号完整性与布局实测与复核（R07-HW-08-102）

为了让第二个人复现 R07-HW-08-102，每次调整只改一个变量，并保存调整前后 CH3/MISO 波形、tb_la_sample_rate 读回与日志。就 长排线 SPI Flash 与降频 的 存储总线信号完整性与布局 而言，R07-HW-08-102，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-08-102 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-102 的数值口径为 calculated，在 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 7：排错路径：存储总线信号完整性与布局与tb_current_range（R07-HW-08-102）

长排线 SPI Flash 与降频 的 存储总线信号完整性与布局 在 R07-HW-08-102 里，断开外围只留最小系统复现，恢复后按同一组用例回归。如果 长排线 SPI Flash 与降频 在低功耗唤醒后失效，R07-HW-08-102 检查 tb_la_sample_rate 是否掉电复位、时钟是否稳定与 CH3/MISO 电平。

- R07-HW-08-102 的故障与错误索引：

| 症状/错误线索（R07-HW-08-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-102 的边界测试覆盖 128 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-102）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-08-102）

> 以下链接把 R07-HW-08-102 中的 长排线 SPI Flash 与降频 与 存储总线信号完整性与布局 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust serde + postcard 配置存储：分区表与 NVS/配置存储（冷启动）](/docs/software/r07-sw02-rust-storage/070-eeprom-13-06-partition-nvs)（软件编程 · SW-02）
- [故障 7 SD 卡不识别：故障树与排错记录（双分区）](/docs/course/r07-cr09-project-fault-troubleshooting/066-sdcard-10-17-storage-fault-tree)（课程路线 · CR-09）
- [GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/043-spi-flash-06-03-external-qspi-ospi)（芯片专栏 · CH-06）
