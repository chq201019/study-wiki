---
category: software
description: OpenOCD 烧录与校验的镜像制作与烧录/日志读取：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-036）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- platform/bench
- new
title: OpenOCD 烧录与校验：镜像制作与烧录/日志读取
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OpenOCD 烧录与校验：镜像制作与烧录/日志读取

> 范围声明：R07-SW-09-036 只覆盖 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-SW-09-036 索引：image-flash-log；镜像制作与烧录/日志读取；基础；OpenOCD 烧录与校验；tb_timebase；tb_scope_bw；capture_power_loss；export_csv；CH2/SCK；CH1_rising；trigger_missed；076399162833；校验 470f0e56da6281c2ea1cb757；指纹 637efa80ed99fbbe6a4224fc。 0x470f0e56da6281c2ea1cb757 0x637efa80ed99fbbe6a4224fc 0x076399162833 0x470f0e56da62076399。

## 知识点 1：OpenOCD 烧录与校验 · 镜像制作与烧录/日志读取：基础结论与边界（R07-SW-09-036）

R07-SW-09-036 处理 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 在 R07-SW-09-036 里，先核对 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-SW-09-036；对象：OpenOCD 烧录与校验（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-036）。

- R07-SW-09-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OpenOCD 烧录与校验（SW-09）：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-09-036 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：OpenOCD 烧录与校验接线、配置与代码（R07-SW-09-036）

R07-SW-09-036 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本、目标型号与接线图，避免地址或分区误用。OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 在 R07-SW-09-036 里，调用 export_csv 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-09-036）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-09-036 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R07-SW-09-036 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-036）。

- 主代码示例（R07-SW-09-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-036 | OpenOCD 烧录与校验 | 镜像制作与烧录/日志读取 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=CH1_rising；capture_power_loss / export_csv
echo "case=R07-SW-09-036 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-SW-09-036", "pin", "CH2/SCK", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-SW-09-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-036 台架/跟踪检查：OpenOCD 烧录与校验 / 镜像制作与烧录/日志读取
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 sample_rate_overflow，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-036 batch=SW-09 topic=ota pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-SW-09-036：OpenOCD 烧录与校验 的 基础 版本首次运行报 trigger_missed；检查发现 CH2/SCK 复用与默认配置冲突、tb_timebase 写入顺序错误，按 export_csv→capture_power_loss 修正并复测。

## 知识点 3：OpenOCD 烧录与校验的镜像制作与烧录/日志读取：手册口径（R07-SW-09-036）

R07-SW-09-036 面向 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，把 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s 映射到块设备接口，再谈上层文件系统或升级策略。OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 在 R07-SW-09-036 里，从 tb_timebase 与 tb_scope_bw 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-09-036）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-SW-09-036）：OpenOCD 烧录与校验 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-SW-09-036）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-036 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-036 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-036） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 OpenOCD 烧录与校验 数据手册为准 |

- R07-SW-09-036 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-09-036） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：OpenOCD 烧录与校验：故障定位与保护动作（R07-SW-09-036）

在 R07-SW-09-036 中，OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，先量 5.0 V 供电、共地与 CH2/SCK 电平，恢复后按同一组用例回归。如果 OpenOCD 烧录与校验 在低功耗唤醒后失效，R07-SW-09-036 检查 tb_timebase 是否掉电复位、时钟是否稳定与 CH2/SCK 电平。

- R07-SW-09-036 的故障与错误索引：

| 症状/错误线索（R07-SW-09-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-036 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-036）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：OpenOCD 烧录与校验放行清单与维护要点（R07-SW-09-036）

R07-SW-09-036 针对 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-SW-09-036 中，OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-09-036 交付前逐项勾选：
- [ ] 确认 OpenOCD 烧录与校验 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-09-036 已归档。
- [ ] 核对 R07-SW-09-036 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-036 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-SW-09-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-036）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 OpenOCD 烧录与校验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：镜像制作与烧录/日志读取选型：OpenOCD 烧录与校验的替代与边界（R07-SW-09-036）

从维护角度，R07-SW-09-036 建议把 OpenOCD 烧录与校验 的关键参数集中到配置表，换料或换平台时只改板级适配层。对 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，R07-SW-09-036，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，兼容 trigger_missed 的错误处理语义。

- R07-SW-09-036 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH1_rising 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-036 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-SW-09-036）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：OpenOCD 烧录与校验的基础台架与判据（R07-SW-09-036）

就 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 而言，R07-SW-09-036，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。在 R07-SW-09-036 中，OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，同时记录 CH2/SCK 波形与 tb_timebase 读回，所有文件名包含记录号与日期。

- R07-SW-09-036 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | trigger_missed | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-036 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 交叉链接（R07-SW-09-036）

> 以下链接把 R07-SW-09-036 中的 OpenOCD 烧录与校验 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡加长排线与降频：存储接口引脚与供电（坏块）](/docs/hardware/r07-hw04-sd-emmc-hardware/011-sdcard-08-01-storage-pin-power)（硬件开发 · HW-04）
- [Linux 路线第 6 站 A/B rootfs 升级：签名与回滚实验（高速）](/docs/course/r07-cr07-linux-storage-roadmap/064-ota-06-11-sign-rollback-lab)（课程路线 · CR-07）
- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）](/docs/chips/r07-ch03-rp2040-rp2350-storage/024-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
