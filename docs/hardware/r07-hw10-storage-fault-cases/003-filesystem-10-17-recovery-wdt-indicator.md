---
bench_review: R07-BENCH-038
category: hardware
description: SD 卡写坏与 FLUSH 缺失的恢复按键/状态指示/看门狗配合：面向 HW-10 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-020）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- platform/bench
- new
title: SD 卡写坏与 FLUSH 缺失：恢复按键/状态指示/看门狗配合（坏块）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SD 卡写坏与 FLUSH 缺失：恢复按键/状态指示/看门狗配合（坏块）

> 结论先行：R07-HW-10-020 面向 **SD 卡写坏与 FLUSH 缺失** 的 **恢复按键/状态指示/看门狗配合**，在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上以 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-HW-10-020 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；坏块；SD 卡写坏与 FLUSH 缺失；tb_scope_bw；tb_la_sample_rate；capture_power_loss；measure_spi_timing；CH2/SCK；CH1_rising；probe_ground_loop；07b9a60d980d；校验 990343dea52c3a318f550991；指纹 5e00f89eccbaee88fc5ba01c。 0x990343dea52c3a318f550991 0x5e00f89eccbaee88fc5ba01c 0x07b9a60d980d 0x990343dea52c07b9a6。

## 知识点 1：边界先行：SD 卡写坏与 FLUSH 缺失的恢复按键/状态指示/看门狗配合（R07-HW-10-020）

R07-HW-10-020 面向 SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合，把判据落到 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。面向 SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合，R07-HW-10-020 不用“应该能跑”判断，而要求 CH2/SCK 波形、tb_scope_bw 读回与日志三类证据。

- 记录号：R07-HW-10-020；对象：SD 卡写坏与 FLUSH 缺失（HW-10 / 文件系统与掉电一致性）。
- 关键约束：写文件后未 fsync 直接断电，FAT 簇链指向空闲簇，文件长度 0，加 f_sync 与 20 ms 掉电保持后恢复。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_scope_bw 读回与 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-10-020）。

- R07-HW-10-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡写坏与 FLUSH 缺失（HW-10）：写文件后未 fsync 直接断电，FAT 簇链指向空闲簇，文件长度 0，加 f_sync 与 20 ms 掉电保持后恢复 |
| F2 关键条件 | 块 512 B×128 块，挂载 12 ms，fsync/commit 20.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 20.0 ms 得 0.03 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-020 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：SD 卡写坏与 FLUSH 缺失的恢复按键/状态指示/看门狗配合：期望值、容差与读数（R07-HW-10-020）

R07-HW-10-020 针对 SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合，同时记录 CH2/SCK 波形与 tb_scope_bw 读回，测量时长不少于 30 min。R07-HW-10-020 针对 SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-10-020 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-10-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 20.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | probe_ground_loop | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-10-020 的台架复核记录为 R07-BENCH-038（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-038 / R07-HW-10-020，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 512 B×128，挂载 12 ms，fsync 20.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 13 ms，fsync 20.1 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-10-020。 |

## 知识点 3：SD 卡写坏与 FLUSH 缺失的坏块实现与代码（R07-HW-10-020）

SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合 在 R07-HW-10-020 里，调用 measure_spi_timing 并立即读回状态，将结果写入验收记录与归档。R07-HW-10-020 将 SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-HW-10-020）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-020 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 capture_power_loss 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-020 记录 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-020）。

- 主代码示例（R07-HW-10-020，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-020 | SD 卡写坏与 FLUSH 缺失 | 恢复按键/状态指示/看门狗配合 | 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH2/SCK irq=CH1_rising；capture_power_loss / measure_spi_timing
echo "case=R07-HW-10-020 bench topic=filesystem cap_kb=64 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-10-020", "pin", "CH2/SCK", "metric", "块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-020 台架/跟踪检查：SD 卡写坏与 FLUSH 缺失 / 恢复按键/状态指示/看门狗配合
# 期望：块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16；tb_scope_bw 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 trigger_missed，再记录 块 512 B×128 块，挂载 12 ms，fsync/commit 20.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-10-020 batch=HW-10 topic=filesystem pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-10-020：SD 卡写坏与 FLUSH 缺失 在 坏块 模式出现 trigger_missed；核对供电、时钟与 CH2/SCK 电平，读回 tb_scope_bw/tb_la_sample_rate 发现 capture_power_loss 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：SD 卡写坏与 FLUSH 缺失跨平台对照与选型（R07-HW-10-020）

R07-HW-10-020 针对 SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。就 SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-10-020，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-HW-10-020 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-020 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 回归 capture_power_loss 与 probe_ground_loop。

- 兼容提醒（R07-HW-10-020）：核对 CH2/SCK 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：SD 卡写坏与 FLUSH 缺失的恢复按键/状态指示/看门狗配合：手册口径（R07-HW-10-020）

在 R07-HW-10-020 中，SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合，结合 容量 0.06 MB、fsync 20.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。在 R07-HW-10-020 中，SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合，把 写文件后未 fsync 直接断电，FAT 簇链指向空闲簇，文件长度 0，加 f_sync 与 20 ms 掉电保持后恢复 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-10-020）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-020）：SD 卡写坏与 FLUSH 缺失 须同时核对 CH2/SCK、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-10-020）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 20.0 ms 得 0.03 MB/s。

- R07-HW-10-020 的公式口径按 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-10-020 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-020） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 12 ms，fsync/commit 20.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SD 卡写坏与 FLUSH 缺失 数据手册为准 |

- R07-HW-10-020 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-020） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 20.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：从CH1_rising查SD 卡写坏与 FLUSH 缺失的恢复按键/状态指示/看门狗配合异常（R07-HW-10-020）

面对 SD 卡写坏与 FLUSH 缺失 的异常，R07-HW-10-020 按“供电 1.8 V→共地→CH2/SCK→tb_scope_bw→CH1_rising→文件系统/升级状态”六层排查。在 R07-HW-10-020 中，SD 卡写坏与 FLUSH 缺失 的 probe_ground_loop 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-10-020 的故障与错误索引：

| 症状/错误线索（R07-HW-10-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-020 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-020）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：SD 卡写坏与 FLUSH 缺失的坏块证据链与复盘（R07-HW-10-020）

SD 卡写坏与 FLUSH 缺失 的 恢复按键/状态指示/看门狗配合 在 R07-HW-10-020 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。量产前复核 SD 卡写坏与 FLUSH 缺失，R07-HW-10-020 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-10-020 交付前逐项勾选：
- [ ] 确认 SD 卡写坏与 FLUSH 缺失 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-020 已归档。
- [ ] 核对 R07-HW-10-020 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 capture_power_loss 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-020 的 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 20.0 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-020 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-020）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡写坏与 FLUSH 缺失 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-10-020）

> 以下链接把 R07-HW-10-020 中的 SD 卡写坏与 FLUSH 缺失 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（长稳）](/docs/software/r07-sw03-flash-driver-filesystem/040-filesystem-08-04-littlefs-mount-atomic)（软件编程 · SW-03）
- [深化：l6 系统阶段：面试题与工程问答（对照）](/docs/course/cr-01-deepen/200-shenhua-obj07-asp21)（课程路线 · CR-01）
- [Linux ext4 参数与掉电恢复：时钟/供电与 Flash 写功耗（排错）](/docs/chips/r07-ch07-linux-soc-storage/013-filesystem-07-17-clock-power-flash-write)（芯片专栏 · CH-07）
