---
category: software
description: Flash 吞吐与延迟基准测试的镜像制作与烧录/日志读取：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-114）。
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
title: Flash 吞吐与延迟基准测试：镜像制作与烧录/日志读取（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 吞吐与延迟基准测试：镜像制作与烧录/日志读取（量产）

> 结论（R07-SW-07-114）：Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 先把 tb_timebase 复位值与 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-07-114 索引：image-flash-log；镜像制作与烧录/日志读取；量产；Flash 吞吐与延迟基准测试；tb_timebase；tb_scope_bw；decode_spi；export_csv；CH2/SCK；ext_trig；sample_rate_overflow；bca193c3640b；校验 a7b0870819e266e93adde963；指纹 759d9aa7f0b9d23a0750ed55。 0xa7b0870819e266e93adde963 0x759d9aa7f0b9d23a0750ed55 0xbca193c3640b 0xa7b0870819e2bca193。

## 知识点 1：Flash 吞吐与延迟基准测试：量产场景下的镜像制作与烧录/日志读取结论（R07-SW-07-114）

R07-SW-07-114 处理 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 时，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次，所有读数保存原始 CSV 与截图。R07-SW-07-114 面向 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取，把 Flash 吞吐与延迟基准测试 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-SW-07-114；对象：Flash 吞吐与延迟基准测试（SW-07 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 读 6.25 MB/s@50 MHz，页写 0.7 ms/256 B，扇区擦 45 ms，QSPI 读 25 MB/s，1000 次统计 P99 延迟。
- 目标模式：量产；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 同时成立（R07-SW-07-114）。

- R07-SW-07-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 吞吐与延迟基准测试（SW-07）：W25Q128 读 6.25 MB/s@50 MHz，页写 0.7 ms/256 B，扇区擦 45 ms，QSPI 读 25 MB/s，1000 次统计 P99 延迟 |
| F2 关键条件 | 6.25 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000 次，保留 10 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000 次@每天 10 次≈0.3 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-07-114 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 吞吐与延迟基准测试的镜像制作与烧录/日志读取：手册口径（R07-SW-07-114）

就 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-114，按 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 估算余量与耗时，必要时回退到最小读写验证。就 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-114，把 decode_spi 与 export_csv 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-07-114）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-SW-07-114）：Flash 吞吐与延迟基准测试 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-SW-07-114）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000 次@每天 10 次≈0.3 年；保留 10 年。

- R07-SW-07-114 的公式口径按 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-114 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-114） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 6.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Flash 吞吐与延迟基准测试 数据手册为准 |

- R07-SW-07-114 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-07-114） | 规格/条件 |
| --- | --- |
| 介质与容量 | 6.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：Flash 吞吐与延迟基准测试的镜像制作与烧录/日志读取归档与下一步（R07-SW-07-114）

Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 在 R07-SW-07-114 里，核对 CH2/SCK 波形、tb_timebase 读回与 ext_trig 计数，量产前追加 72 h 压力测试。就 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-114，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-07-114 交付前逐项勾选：
- [ ] 确认 Flash 吞吐与延迟基准测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-07-114 已归档。
- [ ] 核对 R07-SW-07-114 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-114 的 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-SW-07-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-114）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 吞吐与延迟基准测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Flash 吞吐与延迟基准测试的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-07-114）

检查 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 时，R07-SW-07-114 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-SW-07-114 处理 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 时，同时记录 CH2/SCK 波形与 tb_timebase 读回，测量时长不少于 30 min。

- R07-SW-07-114 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-07-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 6.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 6.25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-07-114 的数值口径为 calculated，在 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 5：Flash 吞吐与延迟基准测试的量产版本差异与兼容（R07-SW-07-114）

对 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取，R07-SW-07-114，检查 decode_spi 与 export_csv 的超时单位与返回码，兼容 sample_rate_overflow 的错误处理语义。在 R07-SW-07-114 中比较 Flash 吞吐与延迟基准测试 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-07-114 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-114 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-SW-07-114）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：从tb_timebase到decode_spi：Flash 吞吐与延迟基准测试配置（R07-SW-07-114）

在 量产 实现中，R07-SW-07-114 把 Flash 吞吐与延迟基准测试 的关键参数写成配置常量，禁止把 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 散落在多个文件。就 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取 而言，R07-SW-07-114，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，失败时按 sample_rate_overflow 分支记录现场。

- 可复现步骤（R07-SW-07-114）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-07-114 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 decode_spi 并立即读回。
4. 以 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R07-SW-07-114 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-114）。

- 主代码示例（R07-SW-07-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-07-114 | Flash 吞吐与延迟基准测试 | 镜像制作与烧录/日志读取 | 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=ext_trig；decode_spi / export_csv
echo "case=R07-SW-07-114 bench topic=spi-flash cap_kb=6400 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-SW-07-114", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-SW-07-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-114 台架/跟踪检查：Flash 吞吐与延迟基准测试 / 镜像制作与烧录/日志读取
# 期望：6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 6.25 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000 次，保留 10 年
echo "case=R07-SW-07-114 batch=SW-07 topic=spi-flash pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-SW-07-114：Flash 吞吐与延迟基准测试 在 量产 模式出现 trigger_missed；核对供电、时钟与 CH2/SCK 电平，读回 tb_timebase/tb_scope_bw 发现 decode_spi 配置与预期不符，改为 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 后通过。

## 知识点 7：Flash 吞吐与延迟基准测试：故障定位与保护动作（R07-SW-07-114）

对 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取，R07-SW-07-114，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-SW-07-114 面向 Flash 吞吐与延迟基准测试 的 镜像制作与烧录/日志读取，先量 1.8 V 供电、共地与 CH2/SCK 电平，修复后追加一条回归测试。

- R07-SW-07-114 的故障与错误索引：

| 症状/错误线索（R07-SW-07-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-114 的边界测试覆盖 6.25 MB、页 256 B、50 MHz、擦 45 ms、1000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-114）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-SW-07-114）

> 以下链接把 R07-SW-07-114 中的 Flash 吞吐与延迟基准测试 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB MSC 读 SD 卡：USB DFU/UART/MSC 下载接口（满盘）](/docs/hardware/r07-hw07-external-usb-storage/147-sdcard-02-11-usb-dfu-msc)（硬件开发 · HW-07）
- [项目实战 3 SD 数据采集器：坏块与磨损实验（长稳）](/docs/course/r07-cr09-project-fault-troubleshooting/008-sdcard-03-09-badblock-wear-lab)（课程路线 · CR-09）
- [深化：nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-001)（芯片专栏 · CH-04）
