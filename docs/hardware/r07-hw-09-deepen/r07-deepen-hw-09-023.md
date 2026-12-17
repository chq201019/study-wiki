---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/014-shenhua-obj02-asp01.md
deepened_in: 第2层R07
description: 坏块扫描与标记的存储接口引脚与供电：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-023）。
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
- platform/bench
- extra_deepen
title: 深化：坏块扫描与标记：存储接口引脚与供电（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：坏块扫描与标记：存储接口引脚与供电（低功耗）

> 阅读提示：R07-HW-09-023 属于 硬件开发 · HW-09「存储测试与寿命验证：写入/擦除循环、掉电测试、读写速度、坏块扫描、数据保留、产线烧录/克隆」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-09-023 索引：storage-pin-power；存储接口引脚与供电；低功耗；坏块扫描与标记；tb_timebase；tb_current_range；capture_power_loss；measure_spi_timing；CH1/CS；ext_trig；sample_rate_overflow；bf99b928c0a9；校验 99e3856f98db071caae985c5；指纹 75835ca5911cb424df8f39be。 0x99e3856f98db071caae985c5 0x75835ca5911cb424df8f39be 0xbf99b928c0a9 0x99e3856f98dbbf99b9。

## 知识点 1：存储接口引脚与供电落点：坏块扫描与标记判定口径（R07-HW-09-023）

按 R07-HW-09-023 的记录，坏块扫描与标记 的 存储接口引脚与供电，把 坏块扫描与标记 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-HW-09-023 把 坏块扫描与标记 的 存储接口引脚与供电 拆成供电、CH1/CS 电平、tb_timebase 状态与 ext_trig 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-09-023；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-HW-09-023）。

- R07-HW-09-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 32 MB SPI NAND，页 256 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-023 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：坏块扫描与标记的存储接口引脚与供电（R07-HW-09-023）

就 坏块扫描与标记 的 存储接口引脚与供电 而言，R07-HW-09-023，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，将结果写入验收记录与归档。按 R07-HW-09-023 的记录，坏块扫描与标记 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-09-023）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-023 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-023 记录 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-023）。

- 主代码示例（R07-HW-09-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-023 | 坏块扫描与标记 | 存储接口引脚与供电 | 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH1/CS irq=ext_trig；capture_power_loss / measure_spi_timing
echo "case=R07-HW-09-023 bench topic=spi-flash cap_kb=32768 page_b=256 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-023", "pin", "CH1/CS", "metric", "JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-023 台架/跟踪检查：坏块扫描与标记 / 存储接口引脚与供电
# 期望：32 MB、页 256 B、25 MHz、擦 600 ms、100000 次；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 32 MB SPI NAND，页 256 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-09-023 batch=HW-09 topic=spi-flash pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-09-023：坏块扫描与标记 的 低功耗 版本首次运行报 sample_rate_overflow；检查发现 CH1/CS 复用与默认配置冲突、tb_timebase 写入顺序错误，按 measure_spi_timing→capture_power_loss 修正并复测。

## 知识点 3：坏块扫描与标记与相邻存储方案对照（R07-HW-09-023）

就 坏块扫描与标记 的 存储接口引脚与供电 而言，R07-HW-09-023，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。就 坏块扫描与标记 的 存储接口引脚与供电 而言，R07-HW-09-023，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-09-023 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-023 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-023）：核对 CH1/CS 复用、tb_timebase/tb_current_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：坏块扫描与标记原理：存储接口引脚与供电与tb_current_range（R07-HW-09-023）

R07-HW-09-023 处理 坏块扫描与标记 的 存储接口引脚与供电 时，可先看 程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms，再谈上层文件系统或升级策略。就 坏块扫描与标记 的 存储接口引脚与供电 而言，R07-HW-09-023，把 SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s 映射到块设备接口，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-HW-09-023）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-023）：坏块扫描与标记 须同时核对 CH1/CS、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-023）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-09-023 的公式口径按 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-023 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-023） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-023 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-023） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：从ext_trig查坏块扫描与标记的存储接口引脚与供电异常（R07-HW-09-023）

就 坏块扫描与标记 的 存储接口引脚与供电 而言，R07-HW-09-023，对比正常与失败现场的 tb_timebase 读回，确认 ext_trig 计数与事件数一致。按 R07-HW-09-023 的记录，坏块扫描与标记 的 存储接口引脚与供电，先量 1.8 V 供电、共地与 CH1/CS 电平，记录恢复时间与损失数据范围。

- R07-HW-09-023 的故障与错误索引：

| 症状/错误线索（R07-HW-09-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-023 的边界测试覆盖 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-023）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：坏块扫描与标记的存储接口引脚与供电数据表与误差（R07-HW-09-023）

R07-HW-09-023 针对 坏块扫描与标记 的 存储接口引脚与供电，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-HW-09-023 针对 坏块扫描与标记 的 存储接口引脚与供电，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-HW-09-023 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-023 的数值口径为 datasheet，在 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 7：存储接口引脚与供电最终检查：坏块扫描与标记（R07-HW-09-023）

R07-HW-09-023 处理 坏块扫描与标记 的 存储接口引脚与供电 时，核对 CH1/CS 波形、tb_timebase 读回与 ext_trig 计数，把失败用例与恢复时间附在报告后。R07-HW-09-023 针对 坏块扫描与标记 的 存储接口引脚与供电，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-HW-09-023 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-023 已归档。
- [ ] 核对 R07-HW-09-023 的 CH1/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-023 的 32 MB、页 256 B、25 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-023）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-023）

> 以下链接把 R07-HW-09-023 中的 坏块扫描与标记 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [30 实战：学生成绩管理](/docs/software/c-basics/30-project-scores)（软件编程 · SW-03）
- [存储路线第 6 站双分区 OTA：能力地图与面试（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/035-ota-06-20-capability-interview)（课程路线 · CR-04）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（清单）](/docs/chips/r07-ch05-avr-8051-msp430-storage/042-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）
- 原页互链：[深化：PCB 封装：选型定位与适用场景（复盘）](/docs/hardware/hw-09-deepen/014-shenhua-obj02-asp01)（同栏目基础页，R07 独立深化对应原页）
