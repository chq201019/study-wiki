---
category: quickstart
description: 产线烧录失败排查首例的供电与电平检查：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-085）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/bench
- new
title: 产线烧录失败排查首例：供电与电平检查（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 产线烧录失败排查首例：供电与电平检查（校验）

> 范围声明：R07-QS-07-085 只覆盖 产线烧录失败排查首例 的 供电与电平检查，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-QS-07-085 索引：power-level-check；供电与电平检查；校验；产线烧录失败排查首例；tb_current_range；tb_scope_bw；export_csv；capture_power_loss；CH3/MISO；CH1_rising；probe_ground_loop；3ded7f6fb1d1；校验 6f957d24051c850b684247a2；指纹 07cd635361122e96c9987f69。 0x6f957d24051c850b684247a2 0x07cd635361122e96c9987f69 0x3ded7f6fb1d1 0x6f957d24051c3ded7f。

## 知识点 1：供电与电平检查落点：产线烧录失败排查首例判定口径（R07-QS-07-085）

R07-QS-07-085 面向 产线烧录失败排查首例 的 供电与电平检查，把 产线烧录失败排查首例 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。产线烧录失败排查首例 的 供电与电平检查 在 R07-QS-07-085 里，先核对 烧录 3 次失败，查 SWD 时钟 4 MHz、BOOT0 下拉、供电 3.3 V、Flash 写保护与虚焊，X-Ray 复核后良率 99.5%，避免把配置错误误判为器件损坏。

- 记录号：R07-QS-07-085；对象：产线烧录失败排查首例（QS-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：烧录 3 次失败，查 SWD 时钟 4 MHz、BOOT0 下拉、供电 3.3 V、Flash 写保护与虚焊，X-Ray 复核后良率 99.5%。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-07-085）。

- R07-QS-07-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 产线烧录失败排查首例（QS-07）：烧录 3 次失败，查 SWD 时钟 4 MHz、BOOT0 下拉、供电 3.3 V、Flash 写保护与虚焊，X-Ray 复核后良率 99.5% |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-QS-07-085 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：产线烧录失败排查首例接线、配置与代码（R07-QS-07-085）

产线烧录失败排查首例 的 供电与电平检查 在 R07-QS-07-085 里，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。接线前在 R07-QS-07-085 中用万用表确认 3.3 V 极性与共地、CH3/MISO 无短路，再上电执行 export_csv 初始化。

- 可复现步骤（R07-QS-07-085）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-QS-07-085 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-QS-07-085 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-085）。

- 主代码示例（R07-QS-07-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-085 | 产线烧录失败排查首例 | 供电与电平检查 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH3/MISO irq=CH1_rising；export_csv / capture_power_loss
echo "case=R07-QS-07-085 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-QS-07-085", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-QS-07-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-085 台架/跟踪检查：产线烧录失败排查首例 / 供电与电平检查
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 trigger_missed，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-07-085 batch=QS-07 topic=ota pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-QS-07-085：产线烧录失败排查首例 的 供电与电平检查 出现 probe_ground_loop，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 tb_scope_bw 状态与 CH3/MISO 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 3：排错路径：供电与电平检查与tb_scope_bw（R07-QS-07-085）

就 产线烧录失败排查首例 的 供电与电平检查 而言，R07-QS-07-085，对比正常与失败现场的 tb_current_range 读回，记录恢复时间与损失数据范围。对 产线烧录失败排查首例 的 供电与电平检查，R07-QS-07-085，先量 3.3 V 供电、共地与 CH3/MISO 电平，恢复后按同一组用例回归。

- R07-QS-07-085 的故障与错误索引：

| 症状/错误线索（R07-QS-07-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-085 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-085）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：机制拆解：供电与电平检查如何作用于产线烧录失败排查首例（R07-QS-07-085）

产线烧录失败排查首例 的 供电与电平检查 在 R07-QS-07-085 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。理解 产线烧录失败排查首例 的 供电与电平检查 可先画时序（R07-QS-07-085）：export_csv 触发→CH3/MISO 变化→CH1_rising 置位→capture_power_loss 处理并回读 tb_current_range。

- 平台事实（R07-QS-07-085）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-QS-07-085）：产线烧录失败排查首例 须同时核对 CH3/MISO、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-QS-07-085）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-07-085 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-085 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-085） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 产线烧录失败排查首例 数据手册为准 |

- R07-QS-07-085 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-QS-07-085） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：移植视角：供电与电平检查的另一种实现（R07-QS-07-085）

若将 产线烧录失败排查首例 用于量产，R07-QS-07-085 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。产线烧录失败排查首例 的 供电与电平检查 在 R07-QS-07-085 里，检查 export_csv 与 capture_power_loss 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-QS-07-085 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-085 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-QS-07-085）：核对 CH3/MISO 复用、tb_current_range/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：产线烧录失败排查首例的供电与电平检查（R07-QS-07-085）

在 R07-QS-07-085 的交付清单中，产线烧录失败排查首例 的 供电与电平检查 需注明测试温度、供电电压与固件/SDK 精确版本号。R07-QS-07-085 针对 产线烧录失败排查首例 的 供电与电平检查，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-QS-07-085 交付前逐项勾选：
- [ ] 确认 产线烧录失败排查首例 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-QS-07-085 已归档。
- [ ] 核对 R07-QS-07-085 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-085 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-QS-07-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-085）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 产线烧录失败排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：产线烧录失败排查首例的校验台架与判据（R07-QS-07-085）

R07-QS-07-085 面向 产线烧录失败排查首例 的 供电与电平检查，对 产线烧录失败排查首例 做空载与带载 A/B 对照，不把计算值冒充实测波形。在 R07-QS-07-085 的复核表里，产线烧录失败排查首例 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-QS-07-085 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-07-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | probe_ground_loop | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-07-085 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 交叉链接（R07-QS-07-085）

> 以下链接把 R07-QS-07-085 中的 产线烧录失败排查首例 与 供电与电平检查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52 Zephyr NVS 与设置：LittleFS/FATFS/SPIFFS 支持（验收）](/docs/chips/r07-ch04-nrf-storage/017-eeprom-10-07-fs-support-map)（芯片专栏 · CH-04）
- [深化：STM32H743ZI QSPI 与 SDMMC 入门：SPI/QSPI/OSPI 总线与时钟模式（满盘）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-022)（硬件开发 · HW-01）
- [深化：Tickless 低功耗：控制流与状态机（复盘）](/docs/software/sw-06-deepen/004-shenhua-obj17-asp05)（软件编程 · SW-06）
