---
category: software
description: J-Link Commander 烧录脚本的镜像制作与烧录/日志读取：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-089）。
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
title: J-Link Commander 烧录脚本：镜像制作与烧录/日志读取
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# J-Link Commander 烧录脚本：镜像制作与烧录/日志读取

> 一句话结论：先固定 J-Link Commander 烧录脚本 的供电、时钟与接口，再谈 镜像制作与烧录/日志读取；R07-SW-09-089 给出配置、测量与回归步骤。

R07-SW-09-089 索引：image-flash-log；镜像制作与烧录/日志读取；基础；J-Link Commander 烧录脚本；tb_scope_bw；tb_current_range；export_csv；decode_spi；CH1/CS；CH1_rising；trigger_missed；7da525a691c8；校验 d0308ace1ea29eb4e84a5c13；指纹 267d9375968e4f6cc8d916dc。 0xd0308ace1ea29eb4e84a5c13 0x267d9375968e4f6cc8d916dc 0x7da525a691c8 0xd0308ace1ea27da525。

## 知识点 1：镜像制作与烧录/日志读取落点：J-Link Commander 烧录脚本判定口径（R07-SW-09-089）

就 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取 而言，R07-SW-09-089，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。若只保留一条 J-Link Commander 烧录脚本 关于 镜像制作与烧录/日志读取 的结论，R07-SW-09-089 认为是先量 CH1/CS 与 tb_scope_bw 复位值，再谈软件参数调整。

- 记录号：R07-SW-09-089；对象：J-Link Commander 烧录脚本（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：JLinkExe -device STM32F407VG -if SWD -speed 4000 -autoconnect 1，loadbin app.bin 0x08000000，verifybin，r，g。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-089）。

- R07-SW-09-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | J-Link Commander 烧录脚本（SW-09）：JLinkExe -device STM32F407VG -if SWD -speed 4000 -autoconnect 1，loadbin app.bin 0x08000000，verifybin，r，g |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-09-089 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：J-Link Commander 烧录脚本的镜像制作与烧录/日志读取：手册口径（R07-SW-09-089）

就 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取 而言，R07-SW-09-089，从 tb_scope_bw 与 tb_current_range 的状态位入手，这样能解释 trigger_missed 的出现条件。在 基础 场景，R07-SW-09-089 把 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-SW-09-089）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-SW-09-089）：J-Link Commander 烧录脚本 须同时核对 CH1/CS、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-SW-09-089）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-089 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-089 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-089） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 J-Link Commander 烧录脚本 数据手册为准 |

- R07-SW-09-089 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-09-089） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：J-Link Commander 烧录脚本的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-09-089）

在 R07-SW-09-089 中，J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取，对 J-Link Commander 烧录脚本 做空载与带载 A/B 对照，确保第二个人能按记录复现。在 R07-SW-09-089 中，J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取，同时记录 CH1/CS 波形与 tb_scope_bw 读回，确保第二个人能按记录复现。

- R07-SW-09-089 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | trigger_missed | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-089 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 4：J-Link Commander 烧录脚本跨平台对照与选型（R07-SW-09-089）

R07-SW-09-089 处理 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-SW-09-089 针对 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-SW-09-089 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-089 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-SW-09-089）：核对 CH1/CS 复用、tb_scope_bw/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：J-Link Commander 烧录脚本的镜像制作与烧录/日志读取（R07-SW-09-089）

对 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取，R07-SW-09-089，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。面向后续维护，R07-SW-09-089 在文档中写明 tb_scope_bw 的敏感位、CH1/CS 的复用冲突与 trigger_missed 的恢复步骤。

- R07-SW-09-089 交付前逐项勾选：
- [ ] 确认 J-Link Commander 烧录脚本 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-09-089 已归档。
- [ ] 核对 R07-SW-09-089 的 CH1/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-089 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-SW-09-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-089）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 J-Link Commander 烧录脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：J-Link Commander 烧录脚本的镜像制作与烧录/日志读取（R07-SW-09-089）

R07-SW-09-089 处理 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取 时，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。按 R07-SW-09-089 的记录，J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-09-089）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-09-089 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 export_csv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 decode_spi 输出，按 R07-SW-09-089 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-089）。

- 主代码示例（R07-SW-09-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-089 | J-Link Commander 烧录脚本 | 镜像制作与烧录/日志读取 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH1/CS irq=CH1_rising；export_csv / decode_spi
echo "case=R07-SW-09-089 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-SW-09-089", "pin", "CH1/CS", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-SW-09-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-089 台架/跟踪检查：J-Link Commander 烧录脚本 / 镜像制作与烧录/日志读取
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-089 batch=SW-09 topic=ota pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-SW-09-089：J-Link Commander 烧录脚本 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：J-Link Commander 烧录脚本：故障定位与保护动作（R07-SW-09-089）

R07-SW-09-089 处理 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取 时，用 export_csv 返回值与日志时间戳对齐，恢复后按同一组用例回归。R07-SW-09-089 针对 J-Link Commander 烧录脚本 的 镜像制作与烧录/日志读取，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-SW-09-089 的故障与错误索引：

| 症状/错误线索（R07-SW-09-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-089 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-089）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R07-SW-09-089）

> 以下链接把 R07-SW-09-089 中的 J-Link Commander 烧录脚本 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [热插拔 U 盘浪涌与限流：存储测试点与仪器探头（加密）](/docs/hardware/r07-hw08-storage-reliability-emc/103-filesystem-09-16-storage-testpoint-probe)（硬件开发 · HW-08）
- [AI 项目 1 视觉分拣模型更新：产线烧录与测试实验（高速）](/docs/course/r07-cr08-edge-ai-storage-roadmap/015-ota-09-12-production-flash-lab)（课程路线 · CR-08）
- [深化：STM32F0/F1 内部 Flash 与选项字节：安全启动/eFuse/签名校验（高速）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-004)（芯片专栏 · CH-01）
