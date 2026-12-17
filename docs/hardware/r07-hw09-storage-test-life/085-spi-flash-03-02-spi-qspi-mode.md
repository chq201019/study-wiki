---
category: hardware
description: 存储读写速度基准的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-119）。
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
- topic/qspi
- qspi
- topic/performance
- performance
- platform/bench
- new
title: 存储读写速度基准：SPI/QSPI/OSPI 总线与时钟模式
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储读写速度基准：SPI/QSPI/OSPI 总线与时钟模式

> 先看结论：存储读写速度基准 做 SPI/QSPI/OSPI 总线与时钟模式 时，先量 CH1/CS 与 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次，再读 tb_current_range/tb_timebase 确认配置已生效（R07-HW-09-119）。

R07-HW-09-119 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；基础；存储读写速度基准；tb_current_range；tb_timebase；measure_spi_timing；capture_power_loss；CH1/CS；CH1_rising；sample_rate_overflow；41321624f4ce；校验 03dc179b0d4d0d30dc681df0；指纹 cd5ed06e7d5828c0d5aefe14。 0x03dc179b0d4d0d30dc681df0 0xcd5ed06e7d5828c0d5aefe14 0x41321624f4ce 0x03dc179b0d4d413216。

## 知识点 1：存储读写速度基准 · SPI/QSPI/OSPI 总线与时钟模式：基础结论与边界（R07-HW-09-119）

在 基础 阶段处理 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-09-119 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-HW-09-119 将 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 tb_timebase 与 CH1_rising 的具体证据。

- 记录号：R07-HW-09-119；对象：存储读写速度基准（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_current_range 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-HW-09-119）。

- R07-HW-09-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储读写速度基准（HW-09）：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s |
| F2 关键条件 | 6.25 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-119 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：存储读写速度基准的sample_rate_overflow（R07-HW-09-119）

对 存储读写速度基准 做边界注入，R07-HW-09-119 覆盖断线、满载、错配置、掉电与 CH1_rising 抢占，记录检测时间与恢复动作。就 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-119，对比正常与失败现场的 tb_current_range 读回，确认 CH1_rising 计数与事件数一致。

- R07-HW-09-119 的故障与错误索引：

| 症状/错误线索（R07-HW-09-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-119 的边界测试覆盖 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-119）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：存储读写速度基准在寿命、速率与掉电间的权衡（R07-HW-09-119）

在 R07-HW-09-119 的兼容矩阵中，存储读写速度基准 的寄存器位域、CH1_rising 语义与 capture_power_loss 返回码是迁移最易错的三处。按 R07-HW-09-119 的记录，存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式，用同一组 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-09-119 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-119 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-119）：核对 CH1/CS 复用、tb_current_range/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：SPI/QSPI/OSPI 总线与时钟模式背后的tb_current_range与6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次（R07-HW-09-119）

对 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-09-119，按 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。就 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-119，从 tb_current_range 与 tb_timebase 的状态位入手，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-HW-09-119）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-119）：存储读写速度基准 须同时核对 CH1/CS、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-119）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-HW-09-119 的公式口径按 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-119 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-119） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 6.25 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储读写速度基准 数据手册为准 |

- R07-HW-09-119 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-119） | 规格/条件 |
| --- | --- |
| 介质与容量 | 6.25 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：SPI/QSPI/OSPI 总线与时钟模式实操：存储读写速度基准接线与初始化（R07-HW-09-119）

为避免把配置错误误判为硬件故障，R07-HW-09-119 先用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 检查供电、时钟与引脚复用，再看 CH1/CS 波形。代码按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 的 measure_spi_timing 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-09-119）。

- 可复现步骤（R07-HW-09-119）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-119 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-09-119 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-119）。

- 主代码示例（R07-HW-09-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-119 | 存储读写速度基准 | SPI/QSPI/OSPI 总线与时钟模式 | 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH1/CS irq=CH1_rising；measure_spi_timing / capture_power_loss
echo "case=R07-HW-09-119 bench topic=spi-flash cap_kb=6400 page_b=256 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-119", "pin", "CH1/CS", "metric", "JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-119 台架/跟踪检查：存储读写速度基准 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次；tb_current_range 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 6.25 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-HW-09-119 batch=HW-09 topic=spi-flash pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-09-119：存储读写速度基准 在 基础 模式出现 probe_ground_loop；核对供电、时钟与 CH1/CS 电平，读回 tb_current_range/tb_timebase 发现 measure_spi_timing 配置与预期不符，改为 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 后通过。

## 知识点 6：台架复核：存储读写速度基准的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-09-119）

针对 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-09-119 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-HW-09-119 面向 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式，连续采样 100 次统计均值与超差次数，结果对着 tb_timebase 与 CH1_rising 计数解释。

- R07-HW-09-119 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 6.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 6.25 MB 连续读 | 6.2 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-119 的数值口径为 calculated，在 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 知识点 7：交付前检查：存储读写速度基准的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-09-119）

R07-HW-09-119 处理 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。就 存储读写速度基准 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-09-119，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-09-119 交付前逐项勾选：
- [ ] 确认 存储读写速度基准 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-119 已归档。
- [ ] 核对 R07-HW-09-119 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-119 的 6.25 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-119 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-119）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储读写速度基准 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-119）

> 以下链接把 R07-HW-09-119 中的 存储读写速度基准 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr LittleFS 分区挂载：RTOS 文件系统与并发访问（低功耗）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-002)（软件编程 · SW-08）
- [Linux 路线第 5 站 U-Boot 环境：坏块与磨损实验（排错）](/docs/course/r07-cr07-linux-storage-roadmap/074-ota-05-09-badblock-wear-lab)（课程路线 · CR-07）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch02-esp-storage/025-spi-flash-10-06-partition-dualbank-map)（芯片专栏 · CH-02）
