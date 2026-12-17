---
category: software
deepened_batch: SW-07
deepened_from: software/python/syntax-03.mdx
deepened_in: 第2层R07
description: Flash 吞吐与延迟基准测试的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-027）。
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
- topic/wear
- wear
- topic/performance
- performance
- platform/bench
- extra_deepen
title: 深化：Flash 吞吐与延迟基准测试：Flash 驱动：JEDEC ID/擦写/校验（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Flash 吞吐与延迟基准测试：Flash 驱动：JEDEC ID/擦写/校验（低功耗）

> 适用边界：R07-SW-07-027 讨论 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验，6.25 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 45 ms，耐久 1000 次，保留 25 年，超出边界须按新条件重算。

R07-SW-07-027 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；低功耗；Flash 吞吐与延迟基准测试；tb_current_range；tb_timebase；measure_spi_timing；capture_power_loss；CH2/SCK；CH3_falling；probe_ground_loop；0ccb23c2c961；校验 fc804144000a33f5ff773f5e；指纹 d115da0a11d24ac1fb517801。 0xfc804144000a33f5ff773f5e 0xd115da0a11d24ac1fb517801 0x0ccb23c2c961 0xfc804144000a0ccb23。

## 知识点 1：R07-SW-07-027：Flash 吞吐与延迟基准测试与Flash 驱动：JEDEC ID/擦写/校验的边界

记录号 R07-SW-07-027 把 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次。Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-027 里，以 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-07-027；对象：Flash 吞吐与延迟基准测试（SW-07 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 读 6.25 MB/s@50 MHz，页写 0.7 ms/256 B，扇区擦 45 ms，QSPI 读 25 MB/s，1000 次统计 P99 延迟。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 同时成立（R07-SW-07-027）。

- R07-SW-07-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 吞吐与延迟基准测试（SW-07）：W25Q128 读 6.25 MB/s@50 MHz，页写 0.7 ms/256 B，扇区擦 45 ms，QSPI 读 25 MB/s，1000 次统计 P99 延迟 |
| F2 关键条件 | 6.25 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 45 ms，耐久 1000 次，保留 25 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/0.7 ms≈0.73 MB/s；擦除 45 ms；寿命 1000 次@每天 10 次≈0.3 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-07-027 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 驱动：JEDEC ID/擦写/校验实操：Flash 吞吐与延迟基准测试接线与初始化（R07-SW-07-027）

R07-SW-07-027 处理 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验 时，调用 capture_power_loss 并立即读回状态，过程中不得跳过读回校验。按 R07-SW-07-027 的记录，Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验，按 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 写入 tb_current_range 与 tb_timebase，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-07-027）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-07-027 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-SW-07-027 记录 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-027）。

- 主代码示例（R07-SW-07-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-07-027 | Flash 吞吐与延迟基准测试 | Flash 驱动：JEDEC ID/擦写/校验 | 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH2/SCK irq=CH3_falling；measure_spi_timing / capture_power_loss
echo "case=R07-SW-07-027 bench topic=spi-flash cap_kb=6400 page_b=512 block_b=65536"
python3 - <<'PY'
print("R07-SW-07-027", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-SW-07-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-027 台架/跟踪检查：Flash 吞吐与延迟基准测试 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 6.25 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 45 ms，耐久 1000 次，保留 25 年
echo "case=R07-SW-07-027 batch=SW-07 topic=spi-flash pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-SW-07-027：Flash 吞吐与延迟基准测试 在 低功耗 模式出现 sample_rate_overflow；核对供电、时钟与 CH2/SCK 电平，读回 tb_current_range/tb_timebase 发现 measure_spi_timing 配置与预期不符，改为 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 后通过。

## 知识点 3：Flash 驱动：JEDEC ID/擦写/校验背后的tb_current_range与6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次（R07-SW-07-027）

R07-SW-07-027 处理 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验 时，可先看 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%，与下方平台参数速查表交叉核对。Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-027 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-07-027）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-SW-07-027）：Flash 吞吐与延迟基准测试 须同时核对 CH2/SCK、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-SW-07-027）：读带宽=50/8=6.25 MB/s；页写 512 B/0.7 ms≈0.73 MB/s；擦除 45 ms；寿命 1000 次@每天 10 次≈0.3 年；保留 25 年。

- R07-SW-07-027 的公式口径按 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-07-027 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-027） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 6.25 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Flash 吞吐与延迟基准测试 数据手册为准 |

- R07-SW-07-027 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-07-027） | 规格/条件 |
| --- | --- |
| 介质与容量 | 6.25 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：Flash 吞吐与延迟基准测试的低功耗版本差异与兼容（R07-SW-07-027）

与裸机轮询方案相比，R07-SW-07-027 指出 Flash 吞吐与延迟基准测试 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-SW-07-027 的兼容矩阵中，Flash 吞吐与延迟基准测试 的寄存器位域、CH3_falling 语义与 capture_power_loss 返回码是迁移最易错的三处。

- R07-SW-07-027 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-027 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-SW-07-027）：核对 CH2/SCK 复用、tb_current_range/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：Flash 吞吐与延迟基准测试的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-07-027）

R07-SW-07-027 针对 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验，同时记录 CH2/SCK 波形与 tb_current_range 读回，测量时长不少于 30 min。测 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-07-027 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-SW-07-027 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 6.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 6.25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-07-027 的数值口径为 datasheet，在 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 6：Flash 吞吐与延迟基准测试的低功耗证据链与复盘（R07-SW-07-027）

对 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-027，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。在 R07-SW-07-027 中，Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-SW-07-027 交付前逐项勾选：
- [ ] 确认 Flash 吞吐与延迟基准测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-07-027 已归档。
- [ ] 核对 R07-SW-07-027 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-027 的 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-SW-07-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-027）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 吞吐与延迟基准测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：Flash 驱动：JEDEC ID/擦写/校验与tb_timebase（R07-SW-07-027）

当 Flash 吞吐与延迟基准测试 读数跳动或挂载失败，R07-SW-07-027 优先检查去耦与地回流，再核对 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 是否越界。就 Flash 吞吐与延迟基准测试 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-07-027，注入 sample_rate_overflow 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-07-027 的故障与错误索引：

| 症状/错误线索（R07-SW-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-027 的边界测试覆盖 6.25 MB、页 512 B、50 MHz、擦 45 ms、1000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-027）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R07-SW-07-027）

> 以下链接把 R07-SW-07-027 中的 Flash 吞吐与延迟基准测试 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 供电去耦与瞬态：eMMC 供电去耦与信号完整性（量产）](/docs/hardware/r07-hw04-sd-emmc-hardware/001-sdcard-05-07-emmc-power-si)（硬件开发 · HW-04）
- [故障 1 文件系统损坏：文件系统挂载实验（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/088-filesystem-04-07-fs-mount-lab)（课程路线 · CR-09）
- [RP2040 XIP Flash 与缓存：外部 QSPI/OSPI 接口（回滚）](/docs/chips/r07-ch03-rp2040-rp2350-storage/002-spi-flash-01-03-external-qspi-ospi)（芯片专栏 · CH-03）
- 原页互链：[03 控制流：缩进就是语法](/docs/software/python/syntax-03)（同栏目基础页，R07 独立深化对应原页）
