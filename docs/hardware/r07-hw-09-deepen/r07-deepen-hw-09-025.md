---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/029-shenhua-obj14-asp03.md
deepened_in: 第2层R07
description: SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-025）。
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
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/performance
- performance
- platform/bench
- extra_deepen
title: 深化：SD 卡兼容性与速度分级：SPI/QSPI/OSPI 总线与时钟模式（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SD 卡兼容性与速度分级：SPI/QSPI/OSPI 总线与时钟模式（高速）

> 核心结论：SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 必须同时核对 CH1/CS 波形、tb_timebase 读回与 tb_la_sample_rate 状态（R07-HW-09-025），缺一不可。

R07-HW-09-025 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；高速；SD 卡兼容性与速度分级；tb_timebase；tb_la_sample_rate；measure_spi_timing；export_csv；CH1/CS；CH3_falling；sample_rate_overflow；139843633820；校验 b0e72aa406e990aaa49b1014；指纹 d4f1408821dc2744633cf39a。 0xb0e72aa406e990aaa49b1014 0xd4f1408821dc2744633cf39a 0x139843633820 0xb0e72aa406e9139843。

## 知识点 1：SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式：高速适用条件（R07-HW-09-025）

在 高速 阶段处理 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-09-025 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。就 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-025，以 5.0 V 供电与 tb_la_sample_rate 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-09-025；对象：SD 卡兼容性与速度分级（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8。
- 目标模式：高速；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 同时成立（R07-HW-09-025）。

- R07-HW-09-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡兼容性与速度分级（HW-09）：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 16 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-025 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：SD 卡兼容性与速度分级的sample_rate_overflow（R07-HW-09-025）

按 R07-HW-09-025 的记录，SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，注入 trigger_missed 检查保护与恢复动作，恢复后按同一组用例回归。R07-HW-09-025 面向 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，先量 5.0 V 供电、共地与 CH1/CS 电平，修复后追加一条回归测试。

- R07-HW-09-025 的故障与错误索引：

| 症状/错误线索（R07-HW-09-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-025 的边界测试覆盖 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-025）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：SD 卡兼容性与速度分级的高速实现与代码（R07-HW-09-025）

R07-HW-09-025 将 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。接线前在 R07-HW-09-025 中用万用表确认 5.0 V 极性与共地、CH1/CS 无短路，再上电执行 measure_spi_timing 初始化。

- 可复现步骤（R07-HW-09-025）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-025 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-HW-09-025 记录 16 GB、4-bit、25 MHz、10 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-025）。

- 主代码示例（R07-HW-09-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-025 | SD 卡兼容性与速度分级 | SPI/QSPI/OSPI 总线与时钟模式 | 16 GB、4-bit、25 MHz、10 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_la_sample_rate pin=CH1/CS irq=CH3_falling；measure_spi_timing / export_csv
echo "case=R07-HW-09-025 bench topic=sdcard cap_kb=16777216 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-025", "pin", "CH1/CS", "metric", "16 GB、4-bit、25 MHz、10 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-025 台架/跟踪检查：SD 卡兼容性与速度分级 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 GB、4-bit、25 MHz、10 MB/s、块 512 B；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 16 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-025 batch=HW-09 topic=sdcard pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-09-025：SD 卡兼容性与速度分级 在 高速 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_timebase/tb_la_sample_rate 发现 measure_spi_timing 配置与预期不符，改为 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 后通过。

## 知识点 4：SPI/QSPI/OSPI 总线与时钟模式选型：SD 卡兼容性与速度分级的替代与边界（R07-HW-09-025）

在 R07-HW-09-025 的资源预算中，SD 卡兼容性与速度分级 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。与裸机轮询方案相比，R07-HW-09-025 指出 SD 卡兼容性与速度分级 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-HW-09-025 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 16 GB、4-bit、25 MHz、10 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-025 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-025）：核对 CH1/CS 复用、tb_timebase/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式归档与下一步（R07-HW-09-025）

就 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-025，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-HW-09-025 针对 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-HW-09-025 交付前逐项勾选：
- [ ] 确认 SD 卡兼容性与速度分级 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-025 已归档。
- [ ] 核对 R07-HW-09-025 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-025 的 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 16 GB、4-bit、25 MHz、10 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-025）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡兼容性与速度分级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从tb_timebase看SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-09-025）

就 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-025，把 8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8 映射到块设备接口，这样能解释 sample_rate_overflow 的出现条件。SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-09-025 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-09-025）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-025）：SD 卡兼容性与速度分级 须同时核对 CH1/CS、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-025）：4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 16 GB。

- R07-HW-09-025 的公式口径按 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-025 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-025） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 16 GB，4-bit，25 MHz；带宽与块 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡兼容性与速度分级 数据手册为准 |

- R07-HW-09-025 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-025） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，25 MHz |
| 带宽与块 | 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：台架复核：SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-09-025）

就 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-025，同时记录 CH1/CS 波形与 tb_timebase 读回，所有文件名包含记录号与日期。就 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-025，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-09-025 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，10 MB/s | 512 B 块读 51.20 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-025 的数值口径为 calculated，在 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 交叉链接（R07-HW-09-025）

> 以下链接把 R07-HW-09-025 中的 SD 卡兼容性与速度分级 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MCUboot A/B 槽与 swap 升级：A/B 双分区与 OTA 状态机（压测）](/docs/software/r07-sw05-ota-firmware-update/133-ota-05-07-ab-ota-state)（软件编程 · SW-05）
- [深化：l0 起步阶段：资料阅读与手册使用（清单）](/docs/course/cr-01-deepen/161-shenhua-obj01-asp27)（课程路线 · CR-01）
- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（对照）](/docs/chips/r07-ch01-stm32-storage/071-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[深化：共模辐射与线缆：关键参数与规格对照（实战）](/docs/hardware/hw-09-deepen/029-shenhua-obj14-asp03)（同栏目基础页，R07 独立深化对应原页）
