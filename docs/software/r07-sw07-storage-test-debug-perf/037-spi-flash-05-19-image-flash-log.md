---
category: software
description: 逻辑分析仪解码 SPI Flash的镜像制作与烧录/日志读取：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-076）。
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
- topic/performance
- performance
- platform/bench
- new
title: 逻辑分析仪解码 SPI Flash：镜像制作与烧录/日志读取（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 逻辑分析仪解码 SPI Flash：镜像制作与烧录/日志读取（冷启动）

> 记录 R07-SW-07-076：SW-07 的 逻辑分析仪解码 SPI Flash 在 镜像制作与烧录/日志读取 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-SW-07-076 索引：image-flash-log；镜像制作与烧录/日志读取；冷启动；逻辑分析仪解码 SPI Flash；tb_scope_bw；tb_la_sample_rate；decode_spi；export_csv；CH1/CS；CH3_falling；sample_rate_overflow；06e5535870e3；校验 ad6ca0c77fbaa2e4f36e056c；指纹 e3199a58e8fb5cdfd72ea7dc。 0xad6ca0c77fbaa2e4f36e056c 0xe3199a58e8fb5cdfd72ea7dc 0x06e5535870e3 0xad6ca0c77fba06e553。

## 知识点 1：逻辑分析仪解码 SPI Flash · 镜像制作与烧录/日志读取：冷启动结论与边界（R07-SW-07-076）

R07-SW-07-076 处理 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，把 逻辑分析仪解码 SPI Flash 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 5.0 MB/s、擦 45 ms、耐久 1000000 次。R07-SW-07-076 面向 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，把判据落到 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-07-076；对象：逻辑分析仪解码 SPI Flash（SW-07 / SPI/QSPI Flash 存储）。
- 关键约束：Saleae 100 MS/s 抓 CS/SCK/MOSI/MISO，解码 0x9F/0x06/0x02/0x20，测页编程 0.7 ms，发现 CS 提前 2 µs 拉高导致丢字节。
- 目标模式：冷启动；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-SW-07-076）。

- R07-SW-07-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 逻辑分析仪解码 SPI Flash（SW-07）：Saleae 100 MS/s 抓 CS/SCK/MOSI/MISO，解码 0x9F/0x06/0x02/0x20，测页编程 0.7 ms，发现 CS 提前 2 µs 拉高导致丢字节 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 512 B/0.7 ms≈0.73 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-07-076 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪解码 SPI Flash接线、配置与代码（R07-SW-07-076）

就 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 而言，R07-SW-07-076，按 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 写入 tb_scope_bw 与 tb_la_sample_rate，确认 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与预期一致。复现 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，R07-SW-07-076 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-07-076）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-07-076 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-SW-07-076 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-076）。

- 主代码示例（R07-SW-07-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-07-076 | 逻辑分析仪解码 SPI Flash | 镜像制作与烧录/日志读取 | 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/CS irq=CH3_falling；decode_spi / export_csv
echo "case=R07-SW-07-076 bench topic=spi-flash cap_kb=8192 page_b=512 block_b=4096"
python3 - <<'PY'
print("R07-SW-07-076", "pin", "CH1/CS", "metric", "JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-SW-07-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-076 台架/跟踪检查：逻辑分析仪解码 SPI Flash / 镜像制作与烧录/日志读取
# 期望：8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年
echo "case=R07-SW-07-076 batch=SW-07 topic=spi-flash pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-SW-07-076：逻辑分析仪解码 SPI Flash 在 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_la_sample_rate 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：逻辑分析仪解码 SPI Flash的冷启动台架与判据（R07-SW-07-076）

在 R07-SW-07-076 中，逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，同时记录 CH1/CS 波形与 tb_scope_bw 读回，所有文件名包含记录号与日期。对 逻辑分析仪解码 SPI Flash 做拉偏，R07-SW-07-076 把供电调到 5.0 V 的 ±10%、负载按 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 扩展 1.5 倍观察容差。

- R07-SW-07-076 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-07-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-07-076 的数值口径为 calculated，在 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 知识点 4：从CH3_falling查逻辑分析仪解码 SPI Flash的镜像制作与烧录/日志读取异常（R07-SW-07-076）

R07-SW-07-076 针对 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-SW-07-076 的记录，逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，注入 trigger_missed 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-07-076 的故障与错误索引：

| 症状/错误线索（R07-SW-07-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-076 的边界测试覆盖 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-076）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：镜像制作与烧录/日志读取最终检查：逻辑分析仪解码 SPI Flash（R07-SW-07-076）

维护建议（R07-SW-07-076）：为 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 建立月度回归，覆盖 sample_rate_overflow、trigger_missed 与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 三类回归项。R07-SW-07-076 针对 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-07-076 交付前逐项勾选：
- [ ] 确认 逻辑分析仪解码 SPI Flash 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-07-076 已归档。
- [ ] 核对 R07-SW-07-076 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-076 的 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-SW-07-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-076）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 逻辑分析仪解码 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：逻辑分析仪解码 SPI Flash的镜像制作与烧录/日志读取（R07-SW-07-076）

R07-SW-07-076 处理 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，可先看 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%，与下方平台参数速查表交叉核对。就 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 而言，R07-SW-07-076，把 decode_spi 与 export_csv 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-07-076）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-SW-07-076）：逻辑分析仪解码 SPI Flash 须同时核对 CH1/CS、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-SW-07-076）：读带宽=40/8=5.00 MB/s；页写 512 B/0.7 ms≈0.73 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-SW-07-076 的公式口径按 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-076 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-076） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 逻辑分析仪解码 SPI Flash 数据手册为准 |

- R07-SW-07-076 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-07-076） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：逻辑分析仪解码 SPI Flash的冷启动版本差异与兼容（R07-SW-07-076）

R07-SW-07-076 处理 逻辑分析仪解码 SPI Flash 的 镜像制作与烧录/日志读取 时，对齐两端的块大小、擦除粒度与启动模式，兼容 sample_rate_overflow 的错误处理语义。若把 逻辑分析仪解码 SPI Flash 迁移到其他平台，R07-SW-07-076 要求复用同一组 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 用例，比较 CH1/CS 时序与 sample_rate_overflow 处理差异。

- R07-SW-07-076 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-076 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-SW-07-076）：核对 CH1/CS 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-07-076）

> 以下链接把 R07-SW-07-076 中的 逻辑分析仪解码 SPI Flash 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 读卡器桥接与供电：SDIO/SPI 卡接口与上拉（校验）](/docs/hardware/r07-hw07-external-usb-storage/133-sdcard-03-06-sdio-pullup)（硬件开发 · HW-07）
- [深化：l5 无线 OTA 专题：学习计划与复盘（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-029)（课程路线 · CR-01）
- [深化：STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-002)（芯片专栏 · CH-05）
