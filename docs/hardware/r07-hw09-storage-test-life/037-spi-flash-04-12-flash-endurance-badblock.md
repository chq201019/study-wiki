---
category: hardware
description: 坏块扫描与标记的Flash 寿命/坏块与数据保留：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-071）。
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
- new
title: 坏块扫描与标记：Flash 寿命/坏块与数据保留（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 坏块扫描与标记：Flash 寿命/坏块与数据保留（清单）

> 实测导向（R07-HW-09-071）：坏块扫描与标记 的 Flash 寿命/坏块与数据保留 采用 calculated 口径，数值条件为 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次，禁止把计算值当实测。

R07-HW-09-071 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；清单；坏块扫描与标记；tb_current_range；tb_scope_bw；capture_power_loss；export_csv；CH3/MISO；ext_trig；trigger_missed；d7bf32a5ac7b；校验 8f4066fa899906d57b356640；指纹 756aaaaa41932d8e437a16e7。 0x8f4066fa899906d57b356640 0x756aaaaa41932d8e437a16e7 0xd7bf32a5ac7b 0x8f4066fa8999d7bf32。

## 知识点 1：Flash 寿命/坏块与数据保留落点：坏块扫描与标记判定口径（R07-HW-09-071）

R07-HW-09-071 处理 坏块扫描与标记 的 Flash 寿命/坏块与数据保留 时，先固定 CH3/MISO 电平与 tb_current_range 复位值，与 trigger_missed 的恢复路径一并检查。R07-HW-09-071 针对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，以 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-071；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-HW-09-071）。

- R07-HW-09-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 2 MB SPI NAND，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-071 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：坏块扫描与标记的Flash 寿命/坏块与数据保留（R07-HW-09-071）

在 R07-HW-09-071 中，坏块扫描与标记 的 Flash 寿命/坏块与数据保留，先执行 capture_power_loss 完成最小初始化，失败时按 trigger_missed 分支记录现场。为复现 R07-HW-09-071，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 tb_scope_bw 状态变化。

- 可复现步骤（R07-HW-09-071）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-071 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-09-071 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-071）。

- 主代码示例（R07-HW-09-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-071 | 坏块扫描与标记 | Flash 寿命/坏块与数据保留 | 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH3/MISO irq=ext_trig；capture_power_loss / export_csv
echo "case=R07-HW-09-071 bench topic=spi-flash cap_kb=2048 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-071", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-071 台架/跟踪检查：坏块扫描与标记 / Flash 寿命/坏块与数据保留
# 期望：2 MB、页 256 B、80 MHz、擦 45 ms、300000 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 2 MB SPI NAND，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-09-071 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-09-071：坏块扫描与标记 在 清单 模式出现 probe_ground_loop；核对供电、时钟与 CH3/MISO 电平，读回 tb_current_range/tb_scope_bw 发现 capture_power_loss 配置与预期不符，改为 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 后通过。

## 知识点 3：异常定位：坏块扫描与标记的trigger_missed（R07-HW-09-071）

对 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，R07-HW-09-071，先量 5.0 V 供电、共地与 CH3/MISO 电平，恢复后按同一组用例回归。按 R07-HW-09-071 的记录，坏块扫描与标记 的 Flash 寿命/坏块与数据保留，先量 5.0 V 供电、共地与 CH3/MISO 电平，确认 ext_trig 计数与事件数一致。

- R07-HW-09-071 的故障与错误索引：

| 症状/错误线索（R07-HW-09-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-071 的边界测试覆盖 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-071）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：坏块扫描与标记的清单台架与判据（R07-HW-09-071）

就 坏块扫描与标记 的 Flash 寿命/坏块与数据保留 而言，R07-HW-09-071，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。对 坏块扫描与标记 做拉偏，R07-HW-09-071 把供电调到 5.0 V 的 ±10%、负载按 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 扩展 1.5 倍观察容差。

- R07-HW-09-071 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-071 的数值口径为 calculated，在 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 知识点 5：交付前检查：坏块扫描与标记的Flash 寿命/坏块与数据保留（R07-HW-09-071）

坏块扫描与标记 的 Flash 寿命/坏块与数据保留 在 R07-HW-09-071 里，核对 CH3/MISO 波形、tb_current_range 读回与 ext_trig 计数，量产前追加 72 h 压力测试。验收 坏块扫描与标记 时，R07-HW-09-071 至少检查 CH3/MISO 波形、tb_current_range 读回、ext_trig 计数、文件系统状态与日志五类证据。

- R07-HW-09-071 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-071 已归档。
- [ ] 核对 R07-HW-09-071 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-071 的 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-071）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：坏块扫描与标记的Flash 寿命/坏块与数据保留（R07-HW-09-071）

在 R07-HW-09-071 中，坏块扫描与标记 的 Flash 寿命/坏块与数据保留，评估 清单 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-HW-09-071 处理 坏块扫描与标记 的 Flash 寿命/坏块与数据保留 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-09-071 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-071 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-09-071）：核对 CH3/MISO 复用、tb_current_range/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：Flash 寿命/坏块与数据保留背后的tb_current_range与2 MB、页 256 B、80 MHz、擦 45 ms、300000 次（R07-HW-09-071）

就 坏块扫描与标记 的 Flash 寿命/坏块与数据保留 而言，R07-HW-09-071，把 capture_power_loss 与 export_csv 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-HW-09-071 面向 坏块扫描与标记 的 Flash 寿命/坏块与数据保留，把 capture_power_loss 与 export_csv 的调用顺序画成时序，确认 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-HW-09-071）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-071）：坏块扫描与标记 须同时核对 CH3/MISO、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-071）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-09-071 的公式口径按 2 MB、页 256 B、80 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-071 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-071） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-071 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-071） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-HW-09-071）

> 以下链接把 R07-HW-09-071 中的 坏块扫描与标记 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust serde + postcard 配置存储：分区表与 NVS/配置存储（排错）](/docs/software/r07-sw02-rust-storage/144-eeprom-13-06-partition-nvs)（软件编程 · SW-02）
- [Rust 路线项目 2 安全 OTA Bootloader：测量仪器与判据](/docs/course/r07-cr06-rust-storage-roadmap/014-ota-08-13-storage-measure-criteria)（课程路线 · CR-06）
- [10 Bootloader 与 IAP 升级](/docs/chips/stm32/bootloader)（芯片专栏 · CH-01）
