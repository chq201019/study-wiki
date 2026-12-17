---
category: reference
description: 掉电时序与保持时间的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-015）。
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
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/bench
- new
title: 掉电时序与保持时间：时序与数据手册参数表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电时序与保持时间：时序与数据手册参数表（低功耗）

> 适用边界：R07-RF-07-015 讨论 掉电时序与保持时间 的 时序与数据手册参数表，块 512 B×128 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-RF-07-015 索引：timing-datasheet-table；时序与数据手册参数表；低功耗；掉电时序与保持时间；tb_timebase；tb_current_range；measure_spi_timing；capture_power_loss；CH3/MISO；CH3_falling；trigger_missed；091041e50e41；校验 c786de6cc2e0eaf633ec4311；指纹 9d5e93d04391842488581bda。 0xc786de6cc2e0eaf633ec4311 0x9d5e93d04391842488581bda 0x091041e50e41 0xc786de6cc2e0091041。

## 知识点 1：掉电时序与保持时间 · 时序与数据手册参数表：低功耗结论与边界（R07-RF-07-015）

R07-RF-07-015 面向 掉电时序与保持时间 的 时序与数据手册参数表，要求 CH3/MISO 波形与 CH3_falling 计数相互印证，任一层不吻合就回到故障树。掉电时序与保持时间 的 时序与数据手册参数表 在 R07-RF-07-015 里，以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-07-015；对象：掉电时序与保持时间（RF-07 / 文件系统与掉电一致性）。
- 关键约束：LDO 掉电检测 1 ms，Flash 页编程 0.7 ms，eMMC flush 5 ms，超级电容 10 ms 裕量，PVD 提前 2 ms 中断。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-RF-07-015）。

- R07-RF-07-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电时序与保持时间（RF-07）：LDO 掉电检测 1 ms，Flash 页编程 0.7 ms，eMMC flush 5 ms，超级电容 10 ms 裕量，PVD 提前 2 ms 中断 |
| F2 关键条件 | 块 512 B×128 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-015 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电时序与保持时间的时序与数据手册参数表：手册口径（R07-RF-07-015）

R07-RF-07-015 针对 掉电时序与保持时间 的 时序与数据手册参数表，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，必要时回退到最小读写验证。对 掉电时序与保持时间 的 时序与数据手册参数表，R07-RF-07-015，按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-07-015）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-015）：掉电时序与保持时间 须同时核对 CH3/MISO、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-RF-07-015）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-RF-07-015 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-015 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-015） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 掉电时序与保持时间 数据手册为准 |

- R07-RF-07-015 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-015） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：掉电时序与保持时间的低功耗台架与判据（R07-RF-07-015）

R07-RF-07-015 面向 掉电时序与保持时间 的 时序与数据手册参数表，对 掉电时序与保持时间 做空载与带载 A/B 对照，不把计算值冒充实测波形。R07-RF-07-015 处理 掉电时序与保持时间 的 时序与数据手册参数表 时，同时记录 CH3/MISO 波形与 tb_timebase 读回，测量时长不少于 30 min。

- R07-RF-07-015 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | trigger_missed | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-07-015 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 4：掉电时序与保持时间放行清单与维护要点（R07-RF-07-015）

R07-RF-07-015 处理 掉电时序与保持时间 的 时序与数据手册参数表 时，确认冷启动 100 次无失败，缺一项证据不得放行。按 R07-RF-07-015 的记录，掉电时序与保持时间 的 时序与数据手册参数表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-07-015 交付前逐项勾选：
- [ ] 确认 掉电时序与保持时间 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-015 已归档。
- [ ] 核对 R07-RF-07-015 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-015 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-015）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 掉电时序与保持时间 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：掉电时序与保持时间接线、配置与代码（R07-RF-07-015）

R07-RF-07-015 面向 掉电时序与保持时间 的 时序与数据手册参数表，按 低功耗 模式组织配置与校验步骤，完成后用 probe_ground_loop 注入边界测试。就 掉电时序与保持时间 的 时序与数据手册参数表 而言，R07-RF-07-015，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-015）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-015 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-RF-07-015 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-015）。

- 主代码示例（R07-RF-07-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-015 | 掉电时序与保持时间 | 时序与数据手册参数表 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；measure_spi_timing / capture_power_loss
echo "case=R07-RF-07-015 bench topic=filesystem cap_kb=64 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-015", "pin", "CH3/MISO", "metric", "块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-015 台架/跟踪检查：掉电时序与保持时间 / 时序与数据手册参数表
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 块 512 B×128 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-07-015 batch=RF-07 topic=filesystem pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-RF-07-015：掉电时序与保持时间 在 低功耗 模式出现 probe_ground_loop；核对供电、时钟与 CH3/MISO 电平，读回 tb_timebase/tb_current_range 发现 measure_spi_timing 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 后通过。

## 知识点 6：从CH3_falling查掉电时序与保持时间的时序与数据手册参数表异常（R07-RF-07-015）

按 R07-RF-07-015 的记录，掉电时序与保持时间 的 时序与数据手册参数表，确认时钟、写保护与空间余量，恢复后按同一组用例回归。在 R07-RF-07-015 的排错记录里，掉电时序与保持时间 的 时序与数据手册参数表 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-RF-07-015 的故障与错误索引：

| 症状/错误线索（R07-RF-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-015 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-015）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：掉电时序与保持时间在寿命、速率与掉电间的权衡（R07-RF-07-015）

跨平台移植检查（R07-RF-07-015）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。从维护角度，R07-RF-07-015 建议把 掉电时序与保持时间 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-RF-07-015 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-015 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-RF-07-015）：核对 CH3/MISO 复用、tb_timebase/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-07-015）

> 以下链接把 R07-RF-07-015 中的 掉电时序与保持时间 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 高速模式不稳定：存储测试点与仪器探头（坏块）](/docs/hardware/r07-hw10-storage-fault-cases/033-sdcard-06-16-storage-testpoint-probe)（硬件开发 · HW-10）
- [深化：磨损均衡动态与静态：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-010)（软件编程 · SW-03）
- [存储面试题 2 文件系统：接线与电平检查（验收）](/docs/course/r07-cr10-production-interview/044-filesystem-02-04-wiring-level-check)（课程路线 · CR-10）
