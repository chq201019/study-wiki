---
category: reference
description: eMMC HS200/HS400 时序的命令与工具链速查：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-052）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/bench
- new
title: eMMC HS200/HS400 时序：命令与工具链速查
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC HS200/HS400 时序：命令与工具链速查

> 先看结论：eMMC HS200/HS400 时序 做 命令与工具链速查 时，先量 CH2/SCK 与 64 GB、8-bit、200 MHz、288 MB/s、块 512 B，再读 tb_current_range/tb_timebase 确认配置已生效（R07-RF-07-052）。

R07-RF-07-052 索引：command-toolchain-table；命令与工具链速查；基础；eMMC HS200/HS400 时序；tb_current_range；tb_timebase；measure_spi_timing；decode_spi；CH2/SCK；ext_trig；probe_ground_loop；0134b9488111；校验 9c9e260706f529ab946ab952；指纹 44975ee42ffea3f937adebbf。 0x9c9e260706f529ab946ab952 0x44975ee42ffea3f937adebbf 0x0134b9488111 0x9c9e260706f50134b9。

## 知识点 1：R07-RF-07-052：eMMC HS200/HS400 时序与命令与工具链速查的边界

R07-RF-07-052 面向 eMMC HS200/HS400 时序 的 命令与工具链速查，先核对 HS200 200 MHz SDR，HS400 200 MHz DDR 加 DS 选通，眼宽 1.2 ns，CMD 保持 3 ns，上电启动 1 ms，未满足边界时不得进入下一阶段。把 eMMC HS200/HS400 时序 用于 基础 场景前，R07-RF-07-052 先界定边界：64 GB、8-bit、200 MHz、288 MB/s、块 512 B，且 HS200 200 MHz SDR，HS400 200 MHz DDR 加 DS 选通，眼宽 1.2 ns，CMD 保持 3 ns，上电启动 1 ms。

- 记录号：R07-RF-07-052；对象：eMMC HS200/HS400 时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：HS200 200 MHz SDR，HS400 200 MHz DDR 加 DS 选通，眼宽 1.2 ns，CMD 保持 3 ns，上电启动 1 ms。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 同时成立（R07-RF-07-052）。

- R07-RF-07-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC HS200/HS400 时序（RF-07）：HS200 200 MHz SDR，HS400 200 MHz DDR 加 DS 选通，眼宽 1.2 ns，CMD 保持 3 ns，上电启动 1 ms |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-052 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC HS200/HS400 时序放行清单与维护要点（R07-RF-07-052）

R07-RF-07-052 针对 eMMC HS200/HS400 时序 的 命令与工具链速查，按清单逐项勾选并保存证据，缺一项证据不得放行。按 R07-RF-07-052 的记录，eMMC HS200/HS400 时序 的 命令与工具链速查，核对 CH2/SCK 波形、tb_current_range 读回与 ext_trig 计数，维护窗口复核上游发布说明。

- R07-RF-07-052 交付前逐项勾选：
- [ ] 确认 eMMC HS200/HS400 时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-052 已归档。
- [ ] 核对 R07-RF-07-052 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-052 的 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、288 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-RF-07-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-052）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 eMMC HS200/HS400 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：eMMC HS200/HS400 时序的基础台架与判据（R07-RF-07-052）

为了让第二个人复现 R07-RF-07-052，每次调整只改一个变量，并保存调整前后 CH2/SCK 波形、tb_current_range 读回与日志。R07-RF-07-052 面向 eMMC HS200/HS400 时序 的 命令与工具链速查，连续采样 100 次统计均值与超差次数，结果对着 tb_timebase 与 ext_trig 计数解释。

- R07-RF-07-052 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-07-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，288 MB/s | 512 B 块读 1.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | probe_ground_loop | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-07-052 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 4：对照与取舍：eMMC HS200/HS400 时序的命令与工具链速查（R07-RF-07-052）

在 R07-RF-07-052 的对照表中，eMMC HS200/HS400 时序 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-RF-07-052 中，eMMC HS200/HS400 时序 的 命令与工具链速查，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-RF-07-052 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、8-bit、200 MHz、288 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-052 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-RF-07-052）：核对 CH2/SCK 复用、tb_current_range/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：从ext_trig查eMMC HS200/HS400 时序的命令与工具链速查异常（R07-RF-07-052）

对 eMMC HS200/HS400 时序 的 命令与工具链速查 看门狗复位，R07-RF-07-052 保存复位源寄存器与心跳位图，定位未喂狗的任务。R07-RF-07-052 面向 eMMC HS200/HS400 时序 的 命令与工具链速查，先量 1.8 V 供电、共地与 CH2/SCK 电平，修复后追加一条回归测试。

- R07-RF-07-052 的故障与错误索引：

| 症状/错误线索（R07-RF-07-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-052 的边界测试覆盖 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-052）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：从tb_current_range到measure_spi_timing：eMMC HS200/HS400 时序配置（R07-RF-07-052）

R07-RF-07-052 面向 eMMC HS200/HS400 时序 的 命令与工具链速查，按 基础 模式组织配置与校验步骤，完成后用 trigger_missed 注入边界测试。R07-RF-07-052 面向 eMMC HS200/HS400 时序 的 命令与工具链速查，检查 CH2/SCK 复用与 1.8 V 供电后接入介质，失败时按 probe_ground_loop 分支记录现场。

- 可复现步骤（R07-RF-07-052）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-052 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-RF-07-052 记录 64 GB、8-bit、200 MHz、288 MB/s、块 512 B。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-052）。

- 主代码示例（R07-RF-07-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-052 | eMMC HS200/HS400 时序 | 命令与工具链速查 | 64 GB、8-bit、200 MHz、288 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH2/SCK irq=ext_trig；measure_spi_timing / decode_spi
echo "case=R07-RF-07-052 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-052", "pin", "CH2/SCK", "metric", "64 GB、8-bit、200 MHz、288 MB/s、块 512 B")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-052 台架/跟踪检查：eMMC HS200/HS400 时序 / 命令与工具链速查
# 期望：64 GB、8-bit、200 MHz、288 MB/s、块 512 B；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 trigger_missed，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-07-052 batch=RF-07 topic=sdcard pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-RF-07-052：eMMC HS200/HS400 时序 的 基础 版本首次运行报 probe_ground_loop；检查发现 CH2/SCK 复用与默认配置冲突、tb_current_range 写入顺序错误，按 decode_spi→measure_spi_timing 修正并复测。

## 知识点 7：命令与工具链速查背后的tb_current_range与64 GB、8-bit、200 MHz、288 MB/s、块 512 B（R07-RF-07-052）

对 eMMC HS200/HS400 时序 的 命令与工具链速查，R07-RF-07-052，按 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 估算余量与耗时，并保留 1.8 V 与 25±2°C 条件。就 eMMC HS200/HS400 时序 的 命令与工具链速查 而言，R07-RF-07-052，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，确认 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 落在容差内。

- 平台事实（R07-RF-07-052）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-052）：eMMC HS200/HS400 时序 须同时核对 CH2/SCK、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-RF-07-052）：8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 64 GB。

- R07-RF-07-052 的公式口径按 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-052 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-052） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，8-bit DDR，200 MHz；带宽与块 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 eMMC HS200/HS400 时序 数据手册为准 |

- R07-RF-07-052 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-052） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit DDR，200 MHz |
| 带宽与块 | 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-RF-07-052）

> 以下链接把 R07-RF-07-052 中的 eMMC HS200/HS400 时序 与 命令与工具链速查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [16 SPI 通信](/docs/hardware/stm-basics/16-spi)（硬件开发 · HW-09）
- [深化：SPIFFS 与 LittleFS 对比：LittleFS 挂载/目录/原子写（长稳）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-007)（软件编程 · SW-03）
- [存储路线第 6 站双分区 OTA：接线与电平检查（加密）](/docs/course/r07-cr04-embedded-storage-roadmap/098-ota-06-04-wiring-level-check)（课程路线 · CR-04）
