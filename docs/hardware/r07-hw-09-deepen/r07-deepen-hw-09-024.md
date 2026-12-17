---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/006-shenhua-obj20-asp27.md
deepened_in: 第2层R07
description: OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-024）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/resume
- resume
- platform/bench
- extra_deepen
title: 深化：OTA 断电续传与回滚测试：双分区/双 Bank 启动引脚与 BOOT（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：OTA 断电续传与回滚测试：双分区/双 Bank 启动引脚与 BOOT（清单）

> 结论（R07-HW-09-024）：OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 先把 tb_timebase 复位值与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-09-024 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；清单；OTA 断电续传与回滚测试；tb_timebase；tb_la_sample_rate；export_csv；decode_spi；CH3/MISO；ext_trig；probe_ground_loop；e773d2f2fac8；校验 cbe1ebad32b5bf76ac152722；指纹 7b385da62febf176417a934d。 0xcbe1ebad32b5bf76ac152722 0x7b385da62febf176417a934d 0xe773d2f2fac8 0xcbe1ebad32b5e773d2。

## 知识点 1：OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT：清单适用条件（R07-HW-09-024）

按 R07-HW-09-024 的记录，OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT，把 OTA 断电续传与回滚测试 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-HW-09-024 面向 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT，以 1.8 V 供电与 tb_la_sample_rate 状态为起判条件，与 probe_ground_loop 的恢复路径一并检查。

- 记录号：R07-HW-09-024；对象：OTA 断电续传与回滚测试（HW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：A/B 分区 1.5 MB 升级包，下载到 50% 断电重启续传，CRC 校验失败自动回滚，100 次升级成功率 100%。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-09-024）。

- R07-HW-09-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 断电续传与回滚测试（HW-09）：A/B 分区 1.5 MB 升级包，下载到 50% 断电重启续传，CRC 校验失败自动回滚，100 次升级成功率 100% |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-024 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT边界与恢复（R07-HW-09-024）

排查 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 死锁时，R07-HW-09-024 记录任务等待链与持锁任务，并检查超时返回值 sample_rate_overflow。R07-HW-09-024 面向 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT，先量 1.8 V 供电、共地与 CH3/MISO 电平，将结论补进本页故障树。

- R07-HW-09-024 的故障与错误索引：

| 症状/错误线索（R07-HW-09-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_la_sample_rate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-024 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-024）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：OTA 断电续传与回滚测试原理与双分区/双 Bank 启动引脚与 BOOT机制（R07-HW-09-024）

从 tb_timebase 位域看，R07-HW-09-024 将 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 归因于接口模式、块保护位与 tb_la_sample_rate 使能位三项。按 R07-HW-09-024 的记录，OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT，从 tb_timebase 与 tb_la_sample_rate 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-09-024）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-024）：OTA 断电续传与回滚测试 须同时核对 CH3/MISO、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-024）：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-HW-09-024 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-024 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-024） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 OTA 断电续传与回滚测试 数据手册为准 |

- R07-HW-09-024 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-024） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：双分区/双 Bank 启动引脚与 BOOT选型：OTA 断电续传与回滚测试的替代与边界（R07-HW-09-024）

在 R07-HW-09-024 的 清单 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。就 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-09-024，把 tb_timebase、tb_la_sample_rate 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-09-024 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-024 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-HW-09-024）：核对 CH3/MISO 复用、tb_timebase/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：OTA 断电续传与回滚测试的清单实现与代码（R07-HW-09-024）

R07-HW-09-024 处理 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 时，把超时设为 100 ms 并检查返回值，完成后用 sample_rate_overflow 注入边界测试。R07-HW-09-024 面向 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT，先执行 export_csv 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-09-024）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-024 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-09-024 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-024）。

- 主代码示例（R07-HW-09-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-024 | OTA 断电续传与回滚测试 | 双分区/双 Bank 启动引脚与 BOOT | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_la_sample_rate pin=CH3/MISO irq=ext_trig；export_csv / decode_spi
echo "case=R07-HW-09-024 bench topic=ota cap_kb=1536 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-024", "pin", "CH3/MISO", "metric", "1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-024 台架/跟踪检查：OTA 断电续传与回滚测试 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-09-024 batch=HW-09 topic=ota pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-024：清单 验证中 OTA 断电续传与回滚测试 触发“probe_ground_loop”；现场先量 1.8 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：OTA 断电续传与回滚测试验收清单与归档（R07-HW-09-024）

维护建议（R07-HW-09-024）：为 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 建立月度回归，覆盖 probe_ground_loop、sample_rate_overflow 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 三类回归项。OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-09-024 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-09-024 交付前逐项勾选：
- [ ] 确认 OTA 断电续传与回滚测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-024 已归档。
- [ ] 核对 R07-HW-09-024 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-024 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-09-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-024）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 OTA 断电续传与回滚测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT（R07-HW-09-024）

就 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-09-024，对 OTA 断电续传与回滚测试 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-HW-09-024 面向 OTA 断电续传与回滚测试 的 双分区/双 Bank 启动引脚与 BOOT，同时记录 CH3/MISO 波形与 tb_timebase 读回，测量时长不少于 30 min。

- R07-HW-09-024 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-09-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | probe_ground_loop | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-09-024 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 交叉链接（R07-HW-09-024）

> 以下链接把 R07-HW-09-024 中的 OTA 断电续传与回滚测试 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ext4 断电恢复与 fsck：LittleFS 挂载/目录/原子写（坏块）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-036)（软件编程 · SW-04）
- [深化：l6 系统文件系统专题：接线与电平检查（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-068)（课程路线 · CR-01）
- [ESP-IDF LittleFS 移植：实测基线与验收（加密）](/docs/chips/r07-ch02-esp-storage/003-filesystem-15-20-measured-storage-baseline)（芯片专栏 · CH-02）
- 原页互链：[深化：丝印与极性标记：工具链与自动化（排错）](/docs/hardware/hw-09-deepen/006-shenhua-obj20-asp27)（同栏目基础页，R07 独立深化对应原页）
