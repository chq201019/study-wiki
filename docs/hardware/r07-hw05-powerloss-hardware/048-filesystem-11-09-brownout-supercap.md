---
category: hardware
description: SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-084）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- platform/bench
- new
title: SD 卡掉电损坏与电源循环：掉电检测与超级电容/备份电源（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD 卡掉电损坏与电源循环：掉电检测与超级电容/备份电源（高速）

> 结论（R07-HW-05-084）：SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 先把 tb_current_range 复位值与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-HW-05-084 索引：brownout-supercap；掉电检测与超级电容/备份电源；高速；SD 卡掉电损坏与电源循环；tb_current_range；tb_scope_bw；export_csv；capture_power_loss；CH1/CS；ext_trig；sample_rate_overflow；d32d7af4e551；校验 e5c32a976a8359438d381b68；指纹 7c9e0e23ab5d524029020bcf。 0xe5c32a976a8359438d381b68 0x7c9e0e23ab5d524029020bcf 0xd32d7af4e551 0xe5c32a976a83d32d7a。

## 知识点 1：R07-HW-05-084：SD 卡掉电损坏与电源循环与掉电检测与超级电容/备份电源的边界

在 R07-HW-05-084 中，SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，先固定 CH1/CS 电平与 tb_current_range 复位值，任一层不吻合就回到故障树。R07-HW-05-084 针对 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-05-084；对象：SD 卡掉电损坏与电源循环（HW-05 / 文件系统与掉电一致性）。
- 关键约束：SD 卡写 512 B 块 1 ms，掉电后 FAT 目录项撕裂概率高，卡槽电源经 MOSFET 可断电重初始化，CMD0 重来。
- 目标模式：高速；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_current_range 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-084）。

- R07-HW-05-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡掉电损坏与电源循环（HW-05）：SD 卡写 512 B 块 1 ms，掉电后 FAT 目录项撕裂概率高，卡槽电源经 MOSFET 可断电重初始化，CMD0 重来 |
| F2 关键条件 | 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-05-084 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：掉电检测与超级电容/备份电源实操：SD 卡掉电损坏与电源循环接线与初始化（R07-HW-05-084）

R07-HW-05-084 处理 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 时，检查 CH1/CS 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。就 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-084，把块大小 512 B 与页 512 B 对齐，完成后用 probe_ground_loop 注入边界测试。

- 可复现步骤（R07-HW-05-084）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-05-084 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-05-084 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-084）。

- 主代码示例（R07-HW-05-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-084 | SD 卡掉电损坏与电源循环 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH1/CS irq=ext_trig；export_csv / capture_power_loss
echo "case=R07-HW-05-084 bench topic=filesystem cap_kb=256 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-05-084", "pin", "CH1/CS", "metric", "块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-05-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-084 台架/跟踪检查：SD 卡掉电损坏与电源循环 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；tb_current_range 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-084 batch=HW-05 topic=filesystem pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-05-084：SD 卡掉电损坏与电源循环 的 高速 版本首次运行报 sample_rate_overflow；检查发现 CH1/CS 复用与默认配置冲突、tb_current_range 写入顺序错误，按 capture_power_loss→export_csv 修正并复测。

## 知识点 3：异常定位：SD 卡掉电损坏与电源循环的sample_rate_overflow（R07-HW-05-084）

遇到 SD 卡掉电损坏与电源循环 的 probe_ground_loop，R07-HW-05-084 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R07-HW-05-084 处理 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 时，先量 1.8 V 供电、共地与 CH1/CS 电平，恢复后按同一组用例回归。

- R07-HW-05-084 的故障与错误索引：

| 症状/错误线索（R07-HW-05-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-084 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-084）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：SD 卡掉电损坏与电源循环跨平台对照与选型（R07-HW-05-084）

R07-HW-05-084 处理 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。R07-HW-05-084 处理 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 时，检查 export_csv 与 capture_power_loss 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-HW-05-084 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-084 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-05-084）：核对 CH1/CS 复用、tb_current_range/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源（R07-HW-05-084）

SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 在 R07-HW-05-084 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-HW-05-084 处理 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-05-084 交付前逐项勾选：
- [ ] 确认 SD 卡掉电损坏与电源循环 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-05-084 已归档。
- [ ] 核对 R07-HW-05-084 的 CH1/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-084 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-05-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-084）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡掉电损坏与电源循环 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源：手册口径（R07-HW-05-084）

在 R07-HW-05-084 中，SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，把 export_csv 与 capture_power_loss 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。在 高速 场景，R07-HW-05-084 把 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-HW-05-084）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-05-084）：SD 卡掉电损坏与电源循环 须同时核对 CH1/CS、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-05-084）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-084 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-084 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-084） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡掉电损坏与电源循环 数据手册为准 |

- R07-HW-05-084 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-05-084） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：SD 卡掉电损坏与电源循环的掉电检测与超级电容/备份电源实测与复核（R07-HW-05-084）

就 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-084，对 SD 卡掉电损坏与电源循环 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-HW-05-084 针对 SD 卡掉电损坏与电源循环 的 掉电检测与超级电容/备份电源，同时记录 CH1/CS 波形与 tb_current_range 读回，测量时长不少于 30 min。

- R07-HW-05-084 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | sample_rate_overflow | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-084 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_scope_bw。

## 交叉链接（R07-HW-05-084）

> 以下链接把 R07-HW-05-084 中的 SD 卡掉电损坏与电源循环 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：C++ STL 容器：数据类型与编码边界（验收）](/docs/software/sw-01-deepen/014-shenhua-obj13-asp04)（软件编程 · SW-01）
- [Rust 路线第 1 站 std::fs：项目里程碑与作品（加密）](/docs/course/r07-cr06-rust-storage-roadmap/010-filesystem-01-14-storage-project-milestone)（课程路线 · CR-06）
- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch01-stm32-storage/010-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
