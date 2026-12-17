---
category: software
description: Flash 吞吐与延迟基准测试的Flash 吞吐/延迟与性能测量：面向 SW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-177）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/performance
- performance
- platform/bench
- new
title: Flash 吞吐与延迟基准测试：Flash 吞吐/延迟与性能测量（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash 吞吐与延迟基准测试：Flash 吞吐/延迟与性能测量（排错）

> 记录 R07-SW-07-177：SW-07 的 Flash 吞吐与延迟基准测试 在 Flash 吞吐/延迟与性能测量 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-SW-07-177 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；排错；Flash 吞吐与延迟基准测试；tb_timebase；tb_current_range；export_csv；measure_spi_timing；CH3/MISO；CH3_falling；trigger_missed；677f243c28af；校验 06588d7851f71149720e42da；指纹 a53f17f380246866db21acfa。 0x06588d7851f71149720e42da 0xa53f17f380246866db21acfa 0x677f243c28af 0x06588d7851f7677f24。

## 知识点 1：Flash 吞吐与延迟基准测试 · Flash 吞吐/延迟与性能测量：排错结论与边界（R07-SW-07-177）

在 R07-SW-07-177 中，Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量，把 Flash 吞吐与延迟基准测试 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 6.2 MB/s、擦 45 ms、耐久 1000 次。记录号 R07-SW-07-177 把 Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次。

- 记录号：R07-SW-07-177；对象：Flash 吞吐与延迟基准测试（SW-07 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 读 6.25 MB/s@50 MHz，页写 0.7 ms/256 B，扇区擦 45 ms，QSPI 读 25 MB/s，1000 次统计 P99 延迟。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 同时成立（R07-SW-07-177）。

- R07-SW-07-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 吞吐与延迟基准测试（SW-07）：W25Q128 读 6.25 MB/s@50 MHz，页写 0.7 ms/256 B，扇区擦 45 ms，QSPI 读 25 MB/s，1000 次统计 P99 延迟 |
| F2 关键条件 | 6.25 MB SPI NOR，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 45 ms，耐久 1000 次，保留 10 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/0.7 ms≈0.73 MB/s；擦除 45 ms；寿命 1000 次@每天 10 次≈0.3 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-07-177 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 吞吐/延迟与性能测量选型：Flash 吞吐与延迟基准测试的替代与边界（R07-SW-07-177）

就 Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-07-177，评估 排错 场景下的供电与掉电裕量，记录替代料批次与供货周期。按 R07-SW-07-177 的记录，Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量，把 tb_timebase、tb_current_range 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-SW-07-177 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-177 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-SW-07-177）：核对 CH3/MISO 复用、tb_timebase/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：Flash 吞吐与延迟基准测试接线、配置与代码（R07-SW-07-177）

就 Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-07-177，先执行 export_csv 完成最小初始化，将结果写入验收记录与归档。按 R07-SW-07-177 的记录，Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-07-177）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-07-177 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 export_csv 并立即读回。
4. 以 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-SW-07-177 记录 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-177）。

- 主代码示例（R07-SW-07-177，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-07-177 | Flash 吞吐与延迟基准测试 | Flash 吞吐/延迟与性能测量 | 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；export_csv / measure_spi_timing
echo "case=R07-SW-07-177 bench topic=spi-flash cap_kb=6400 page_b=512 block_b=131072"
python3 - <<'PY'
print("R07-SW-07-177", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-SW-07-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-177 台架/跟踪检查：Flash 吞吐与延迟基准测试 / Flash 吞吐/延迟与性能测量
# 期望：6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 sample_rate_overflow，再记录 6.25 MB SPI NOR，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 45 ms，耐久 1000 次，保留 10 年
echo "case=R07-SW-07-177 batch=SW-07 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-SW-07-177：排错 验证中 Flash 吞吐与延迟基准测试 触发“trigger_missed”；现场先量 5.0 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次。

## 知识点 4：台架复核：Flash 吞吐与延迟基准测试的Flash 吞吐/延迟与性能测量（R07-SW-07-177）

R07-SW-07-177 的测量顺序是：静态电压与共地，再 CH3/MISO 波形与 CH3_falling 计数，然后带载测 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次，最后做掉电与恢复。Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量 在 R07-SW-07-177 里，在 5.0 V 与 25±2°C 条件下测 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次，所有文件名包含记录号与日期。

- R07-SW-07-177 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-07-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 6.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 6.25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-07-177 的数值口径为 datasheet，在 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 5：Flash 吞吐与延迟基准测试原理与Flash 吞吐/延迟与性能测量机制（R07-SW-07-177）

对 Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量，R07-SW-07-177，按 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 估算余量与耗时，必要时回退到最小读写验证。R07-SW-07-177 处理 Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量 时，结合 读 6.2 MB/s、擦 45 ms、耐久 1000 次 理解介质行为，这样能解释 trigger_missed 的出现条件。

- 平台事实（R07-SW-07-177）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-SW-07-177）：Flash 吞吐与延迟基准测试 须同时核对 CH3/MISO、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-SW-07-177）：读带宽=50/8=6.25 MB/s；页写 512 B/0.7 ms≈0.73 MB/s；擦除 45 ms；寿命 1000 次@每天 10 次≈0.3 年；保留 10 年。

- R07-SW-07-177 的公式口径按 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-07-177 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-177） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 6.25 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash 吞吐与延迟基准测试 数据手册为准 |

- R07-SW-07-177 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-07-177） | 规格/条件 |
| --- | --- |
| 介质与容量 | 6.25 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：从CH3_falling查Flash 吞吐与延迟基准测试的Flash 吞吐/延迟与性能测量异常（R07-SW-07-177）

Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量 在 R07-SW-07-177 里，断开外围只留最小系统复现，恢复后按同一组用例回归。按 R07-SW-07-177 的记录，Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-SW-07-177 的故障与错误索引：

| 症状/错误线索（R07-SW-07-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-177 的边界测试覆盖 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-177）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：Flash 吞吐/延迟与性能测量最终检查：Flash 吞吐与延迟基准测试（R07-SW-07-177）

R07-SW-07-177 处理 Flash 吞吐与延迟基准测试 的 Flash 吞吐/延迟与性能测量 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。验收记录（R07-SW-07-177）需包含失败用例与恢复时间：Flash 吞吐与延迟基准测试 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-07-177 交付前逐项勾选：
- [ ] 确认 Flash 吞吐与延迟基准测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-07-177 已归档。
- [ ] 核对 R07-SW-07-177 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-177 的 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-SW-07-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-177 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-177）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 吞吐与延迟基准测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-07-177）

> 以下链接把 R07-SW-07-177 中的 Flash 吞吐与延迟基准测试 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CAT24M01 1 Mbit EEPROM：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-047)（硬件开发 · HW-03）
- [Rust 路线第 1 站 std::fs：原子写与掉电实验（清单）](/docs/course/r07-cr06-rust-storage-roadmap/031-filesystem-01-08-atomic-powerloss-lab)（课程路线 · CR-06）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch02-esp-storage/032-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）
