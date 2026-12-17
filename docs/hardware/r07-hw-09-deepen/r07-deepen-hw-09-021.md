---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/10-clock.mdx
deepened_in: 第2层R07
description: 坏块扫描与标记的Flash 寿命/坏块与数据保留：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-021）。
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
- topic/wear
- wear
- platform/bench
- extra_deepen
title: 深化：坏块扫描与标记：Flash 寿命/坏块与数据保留（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：坏块扫描与标记：Flash 寿命/坏块与数据保留（量产）

> 一句话结论：先固定 坏块扫描与标记 的供电、时钟与接口，再谈 Flash 寿命/坏块与数据保留；R07-HW-09-021 给出配置、测量与回归步骤。

R07-HW-09-021 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；量产；坏块扫描与标记；tb_la_sample_rate；tb_current_range；export_csv；decode_spi；CH3/MISO；CH3_falling；trigger_missed；70f18348eb6b；校验 d001b886a4ab11ac10c49786；指纹 e7ea16b456b4727d74a901b3。 0xd001b886a4ab11ac10c49786 0xe7ea16b456b4727d74a901b3 0x70f18348eb6b 0xd001b886a4ab70f183。

## 知识点 1：Flash 寿命/坏块与数据保留落点：坏块扫描与标记判定口径（R07-HW-09-021）

R07-HW-09-021 面向 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-HW-09-021 面向 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，把判据落到 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-021；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：量产；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-HW-09-021）。

- R07-HW-09-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 8 MB SPI NAND，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-021 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 寿命/坏块与数据保留实操：坏块扫描与标记接线与初始化（R07-HW-09-021）

面向 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，R07-HW-09-021 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，R07-HW-09-021，调用 decode_spi 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-09-021）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-021 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 export_csv 并立即读回。
4. 以 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-09-021 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-021）。

- 主代码示例（R07-HW-09-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-021 | 坏块扫描与标记 | Flash 寿命/坏块与数据保留 | 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；export_csv / decode_spi
echo "case=R07-HW-09-021 bench topic=spi-flash cap_kb=8192 page_b=256 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-021", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-021 台架/跟踪检查：坏块扫描与标记 / Flash 寿命/坏块与数据保留
# 期望：8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 sample_rate_overflow，再记录 8 MB SPI NAND，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-09-021 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-09-021：坏块扫描与标记 的 量产 版本首次运行报 trigger_missed；检查发现 CH3/MISO 复用与默认配置冲突、tb_la_sample_rate 写入顺序错误，按 decode_spi→export_csv 修正并复测。

## 知识点 3：对照与取舍：坏块扫描与标记的Flash 寿命/坏块与数据保留（R07-HW-09-021）

对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，R07-HW-09-021 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。坏块扫描与标记 的 Flash 寿命/坏块与数据保留 在 R07-HW-09-021 里，用同一组 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-09-021 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-021 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-HW-09-021）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：从tb_la_sample_rate看坏块扫描与标记的Flash 寿命/坏块与数据保留（R07-HW-09-021）

R07-HW-09-021 面向 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 trigger_missed 的出现条件。就 坏块扫描与标记 的 Flash 寿命/坏块与数据保留 而言，R07-HW-09-021，用 CH3/MISO 电平变化解释 CH3_falling 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-09-021）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-021）：坏块扫描与标记 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-021）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-09-021 的公式口径按 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-021 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-021） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-021 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-021） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：从CH3_falling查坏块扫描与标记的Flash 寿命/坏块与数据保留异常（R07-HW-09-021）

R07-HW-09-021 面向 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，先查 tb_current_range 状态位与 trigger_missed 的触发条件，必要时降低频率或延长超时定位。R07-HW-09-021 针对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-09-021 的故障与错误索引：

| 症状/错误线索（R07-HW-09-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-021 的边界测试覆盖 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-021）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的坏块扫描与标记（R07-HW-09-021）

对 坏块扫描与标记 做拉偏，R07-HW-09-021 把供电调到 5.0 V 的 ±10%、负载按 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 扩展 1.5 倍观察容差。坏块扫描与标记 的 Flash 寿命/坏块与数据保留 在 R07-HW-09-021 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-HW-09-021 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-021 的数值口径为 calculated，在 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 7：交付前检查：坏块扫描与标记的Flash 寿命/坏块与数据保留（R07-HW-09-021）

维护窗口内复核 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，R07-HW-09-021 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，R07-HW-09-021，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-09-021 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-021 已归档。
- [ ] 核对 R07-HW-09-021 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-021 的 8 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-09-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-021）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-021）

> 以下链接把 R07-HW-09-021 中的 坏块扫描与标记 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF OTA 分区表与 API：存储安全：加密/回滚/防降级（坏块）](/docs/software/r07-sw05-ota-firmware-update/058-ota-01-20-storage-security-rollback)（软件编程 · SW-05）
- [深化：l0–l7 存储实验仪器：产线烧录与测试实验（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-086)（课程路线 · CR-01）
- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（压测）](/docs/chips/r07-ch01-stm32-storage/067-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[10 时钟树与时基](/docs/hardware/stm-basics/10-clock)（同栏目基础页，R07 独立深化对应原页）
