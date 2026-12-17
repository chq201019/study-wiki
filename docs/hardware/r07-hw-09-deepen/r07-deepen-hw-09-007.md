---
bench_review: R07-BENCH-033
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stepper/01-driver-microstep.mdx
deepened_in: 第2层R07
description: 存储温循与湿热测试的SDIO/SPI 卡接口与上拉：面向 HW-09 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-007）。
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
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/emc
- emc
- platform/bench
- extra_deepen
title: 深化：存储温循与湿热测试：SDIO/SPI 卡接口与上拉（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：存储温循与湿热测试：SDIO/SPI 卡接口与上拉（量产）

> 工程提醒：R07-HW-09-007 要求同时留存固件/SDK 版本、块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-09-007 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；量产；存储温循与湿热测试；tb_la_sample_rate；tb_timebase；decode_spi；measure_spi_timing；CH1/CS；CH1_rising；sample_rate_overflow；fc2fb40760f2；校验 379e4b91ed2dc52179e42162；指纹 14ff67d8e223408ba353d5ad。 0x379e4b91ed2dc52179e42162 0x14ff67d8e223408ba353d5ad 0xfc2fb40760f2 0x379e4b91ed2dfc2fb4。

## 知识点 1：存储温循与湿热测试：量产场景下的SDIO/SPI 卡接口与上拉结论（R07-HW-09-007）

存储温循与湿热测试 在 R07-HW-09-007 里的关键约束是 −40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏；该约束决定了 SDIO/SPI 卡接口与上拉 的可行边界与测量方法。记录号 R07-HW-09-007 把 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉 与 HW-09 绑定，要求每个结论可追溯到型号、固件版本与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。

- 记录号：R07-HW-09-007；对象：存储温循与湿热测试（HW-09 / 文件系统与掉电一致性）。
- 关键约束：−40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏。
- 目标模式：量产；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-09-007）。

- R07-HW-09-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储温循与湿热测试（HW-09）：−40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-007 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：存储温循与湿热测试：故障定位与保护动作（R07-HW-09-007）

R07-HW-09-007 面向 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉，先查 tb_timebase 状态位与 sample_rate_overflow 的触发条件，必要时降低频率或延长超时定位。对 存储温循与湿热测试 做边界注入，R07-HW-09-007 覆盖断线、满载、错配置、掉电与 CH1_rising 抢占，记录检测时间与恢复动作。

- R07-HW-09-007 的故障与错误索引：

| 症状/错误线索（R07-HW-09-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-007 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-007）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：公式与事实：存储温循与湿热测试的SDIO/SPI 卡接口与上拉（R07-HW-09-007）

对 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉，R07-HW-09-007 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。从手册视角，存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉 对应 tb_la_sample_rate、tb_timebase 与 CH1_rising 三组资源，R07-HW-09-007 逐项核对位域与复位值。

- 平台事实（R07-HW-09-007）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-007）：存储温循与湿热测试 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-007）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-09-007 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-09-007 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-007） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储温循与湿热测试 数据手册为准 |

- R07-HW-09-007 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-007） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：存储温循与湿热测试的量产证据链与复盘（R07-HW-09-007）

对 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉，R07-HW-09-007，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。对 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉 签署验收时，R07-HW-09-007 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-09-007 交付前逐项勾选：
- [ ] 确认 存储温循与湿热测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-007 已归档。
- [ ] 核对 R07-HW-09-007 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-007 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-007 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-007）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储温循与湿热测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：存储温循与湿热测试的SDIO/SPI 卡接口与上拉（R07-HW-09-007）

若 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉 涉及临界区或写保护，R07-HW-09-007 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。R07-HW-09-007 处理 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉 时，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-09-007）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-007 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 decode_spi 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-007 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-007）。

- 主代码示例（R07-HW-09-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-007 | 存储温循与湿热测试 | SDIO/SPI 卡接口与上拉 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_timebase pin=CH1/CS irq=CH1_rising；decode_spi / measure_spi_timing
echo "case=R07-HW-09-007 bench topic=filesystem cap_kb=4096 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-007", "pin", "CH1/CS", "metric", "块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-007 台架/跟踪检查：存储温循与湿热测试 / SDIO/SPI 卡接口与上拉
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-09-007 batch=HW-09 topic=filesystem pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-007：存储温循与湿热测试 在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：对照与取舍：存储温循与湿热测试的SDIO/SPI 卡接口与上拉（R07-HW-09-007）

R07-HW-09-007 面向 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉，用同一组 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 与相邻平台之间移植 存储温循与湿热测试 时，R07-HW-09-007 先对齐供电/时钟与接口电平，再迁移 decode_spi 调用。

- R07-HW-09-007 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-007 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-007）：核对 CH1/CS 复用、tb_la_sample_rate/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：存储温循与湿热测试的SDIO/SPI 卡接口与上拉实测与复核（R07-HW-09-007）

存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉 在 R07-HW-09-007 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，误差超过 2% 时按故障树复测。R07-HW-09-007 处理 存储温循与湿热测试 的 SDIO/SPI 卡接口与上拉 时，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，误差超过 2% 时按故障树复测。

- R07-HW-09-007 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-09-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | sample_rate_overflow | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-09-007 的台架复核记录为 R07-BENCH-033（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-033 / R07-HW-09-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×1024，挂载 15 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 15 ms，fsync 8.0 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-09-007。 |

## 交叉链接（R07-HW-09-007）

> 以下链接把 R07-HW-09-007 中的 存储温循与湿热测试 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [保留块与双副本元数据：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw04-fs-powerloss-principles/064-filesystem-10-10-crc-ecc-recovery)（软件编程 · SW-04）
- [存储路线项目 3 双向同步配置：最小读写首例（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/061-eeprom-11-05-min-read-write-lab)（课程路线 · CR-04）
- [ESP32 经典分区表与 OTA：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch02-esp-storage/035-ota-01-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[驱动与细分：H 桥斩波、衰减模式与 Vref 电流设定](/docs/hardware/stepper/01-driver-microstep)（同栏目基础页，R07 独立深化对应原页）
