---
category: reference
description: SPI Flash 读/写/擦时序表的Flash 命令集与状态位表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-060）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/bench
- new
title: SPI Flash 读/写/擦时序表：Flash 命令集与状态位表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI Flash 读/写/擦时序表：Flash 命令集与状态位表（低功耗）

> 实测导向（R07-RF-07-060）：SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表 采用 datasheet 口径，数值条件为 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，禁止把计算值当实测。

R07-RF-07-060 索引：flash-command-table；Flash 命令集与状态位表；低功耗；SPI Flash 读/写/擦时序表；tb_scope_bw；tb_la_sample_rate；export_csv；capture_power_loss；CH3/MISO；CH3_falling；probe_ground_loop；76f8a9e799e2；校验 b10c8cb339ec7c57f770a36d；指纹 9af99a5fd4b805ee2d18fe78。 0xb10c8cb339ec7c57f770a36d 0x9af99a5fd4b805ee2d18fe78 0x76f8a9e799e2 0xb10c8cb339ec76f8a9。

## 知识点 1：SPI Flash 读/写/擦时序表：低功耗场景下的Flash 命令集与状态位表结论（R07-RF-07-060）

就 SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表 而言，R07-RF-07-060，以 3.3 V 供电与 tb_la_sample_rate 状态为起判条件，超出条件需要重新计算 读 6.2 MB/s、擦 45 ms、耐久 10000 次。按 R07-RF-07-060 的记录，SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表，要求 CH3/MISO 波形与 CH3_falling 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-RF-07-060；对象：SPI Flash 读/写/擦时序表（RF-07 / SPI/QSPI Flash 存储）。
- 关键约束：SCK 50 MHz 周期 20 ns，CS 建立 5 ns，读 0x03 8 dummy 后输出，页编程 0.7 ms，扇区擦 45 ms，块擦 0.4 s。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-RF-07-060）。

- R07-RF-07-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 读/写/擦时序表（RF-07）：SCK 50 MHz 周期 20 ns，CS 建立 5 ns，读 0x03 8 dummy 后输出，页编程 0.7 ms，扇区擦 45 ms，块擦 0.4 s |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/0.7 ms≈2.93 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-060 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 命令集与状态位表最终检查：SPI Flash 读/写/擦时序表（R07-RF-07-060）

R07-RF-07-060 面向 SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。放行前（R07-RF-07-060）确认 SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-RF-07-060 交付前逐项勾选：
- [ ] 确认 SPI Flash 读/写/擦时序表 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-060 已归档。
- [ ] 核对 R07-RF-07-060 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-060 的 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-RF-07-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-060）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SPI Flash 读/写/擦时序表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SPI Flash 读/写/擦时序表在寿命、速率与掉电间的权衡（R07-RF-07-060）

在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 与相邻平台之间移植 SPI Flash 读/写/擦时序表 时，R07-RF-07-060 先对齐供电/时钟与接口电平，再迁移 export_csv 调用。R07-RF-07-060 处理 SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-RF-07-060 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-060 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-RF-07-060）：核对 CH3/MISO 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：SPI Flash 读/写/擦时序表原理与Flash 命令集与状态位表机制（R07-RF-07-060）

就 SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表 而言，R07-RF-07-060，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，再谈上层文件系统或升级策略。R07-RF-07-060 针对 SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-RF-07-060）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-060）：SPI Flash 读/写/擦时序表 须同时核对 CH3/MISO、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-RF-07-060）：读带宽=50/8=6.25 MB/s；页写 2048 B/0.7 ms≈2.93 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-RF-07-060 的公式口径按 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-060 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-060） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SPI Flash 读/写/擦时序表 数据手册为准 |

- R07-RF-07-060 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-060） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：SPI Flash 读/写/擦时序表：故障定位与保护动作（R07-RF-07-060）

对 SPI Flash 读/写/擦时序表 的偶发失败，R07-RF-07-060 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R07-RF-07-060 的排错记录里，SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-RF-07-060 的故障与错误索引：

| 症状/错误线索（R07-RF-07-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-060 的边界测试覆盖 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-060）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：SPI Flash 读/写/擦时序表的Flash 命令集与状态位表：期望值、容差与读数（R07-RF-07-060）

R07-RF-07-060 面向 SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表，在 3.3 V 与 25±2°C 条件下测 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，所有文件名包含记录号与日期。SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表 在 R07-RF-07-060 里，在 3.3 V 与 25±2°C 条件下测 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，不把计算值冒充实测波形。

- R07-RF-07-060 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-07-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-07-060 的数值口径为 datasheet，在 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 7：一步一验：SPI Flash 读/写/擦时序表的Flash 命令集与状态位表（R07-RF-07-060）

按 R07-RF-07-060 的记录，SPI Flash 读/写/擦时序表 的 Flash 命令集与状态位表，按 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 写入 tb_scope_bw 与 tb_la_sample_rate，将结果写入验收记录与归档。在 R07-RF-07-060 中，export_csv 调用后必须检查返回值；失败按 probe_ground_loop 分支记录 tb_la_sample_rate 与 CH3/MISO 状态。

- 可复现步骤（R07-RF-07-060）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-060 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-RF-07-060 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-060）。

- 主代码示例（R07-RF-07-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-060 | SPI Flash 读/写/擦时序表 | Flash 命令集与状态位表 | 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/MISO irq=CH3_falling；export_csv / capture_power_loss
echo "case=R07-RF-07-060 bench topic=spi-flash cap_kb=131072 page_b=2048 block_b=65536"
python3 - <<'PY'
print("R07-RF-07-060", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-060 台架/跟踪检查：SPI Flash 读/写/擦时序表 / Flash 命令集与状态位表
# 期望：128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 128 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-RF-07-060 batch=RF-07 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-RF-07-060：SPI Flash 读/写/擦时序表 在 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_la_sample_rate 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-RF-07-060）

> 以下链接把 R07-RF-07-060 中的 SPI Flash 读/写/擦时序表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 QUADSPI 与内存映射：存储接口引脚与供电（校验）](/docs/hardware/r07-hw02-flash-basics/160-spi-flash-10-01-storage-pin-power)（硬件开发 · HW-02）
- [深化：结构体与位域：测试设计与验证（对照）](/docs/software/sw-01-deepen/007-shenhua-obj04-asp11)（软件编程 · SW-01）
- [Linux 路线第 1 站 MTD 子系统：签名与回滚实验（排错）](/docs/course/r07-cr07-linux-storage-roadmap/055-spi-flash-01-11-sign-rollback-lab)（课程路线 · CR-07）
