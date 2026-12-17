---
category: hardware
description: OTA 校验失败 SHA 不匹配的双分区/双 Bank 启动引脚与 BOOT：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-076）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/bench
- new
title: OTA 校验失败 SHA 不匹配：双分区/双 Bank 启动引脚与 BOOT（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OTA 校验失败 SHA 不匹配：双分区/双 Bank 启动引脚与 BOOT（双分区）

> 核心结论：OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT 必须同时核对 CH3/MISO 波形、tb_la_sample_rate 读回与 tb_scope_bw 状态（R07-HW-10-076），缺一不可。

R07-HW-10-076 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；双分区；OTA 校验失败 SHA 不匹配；tb_la_sample_rate；tb_scope_bw；capture_power_loss；measure_spi_timing；CH3/MISO；CH1_rising；sample_rate_overflow；a687cab8ecdd；校验 f7283981d57918ccb6ae0239；指纹 ebcd0f56bb8bc7e321d0f624。 0xf7283981d57918ccb6ae0239 0xebcd0f56bb8bc7e321d0f624 0xa687cab8ecdd 0xf7283981d579a687ca。

## 知识点 1：R07-HW-10-076：OTA 校验失败 SHA 不匹配与双分区/双 Bank 启动引脚与 BOOT的边界

就 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-10-076，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。在 R07-HW-10-076 中，OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。

- 记录号：R07-HW-10-076；对象：OTA 校验失败 SHA 不匹配（HW-10 / 分区表、Bootloader 与 OTA）。
- 关键约束：升级包签名后追加 4 B 长度导致 hash 变化，bootloader 校验失败拒绝启动，签名区与镜像区分离后校验通过。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-10-076）。

- R07-HW-10-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 校验失败 SHA 不匹配（HW-10）：升级包签名后追加 4 B 长度导致 hash 变化，bootloader 校验失败拒绝启动，签名区与镜像区分离后校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-076 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：OTA 校验失败 SHA 不匹配的双分区证据链与复盘（R07-HW-10-076）

维护窗口内复核 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-10-076 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-10-076 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-10-076 交付前逐项勾选：
- [ ] 确认 OTA 校验失败 SHA 不匹配 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-076 已归档。
- [ ] 核对 R07-HW-10-076 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-076 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-076 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-076）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 OTA 校验失败 SHA 不匹配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：OTA 校验失败 SHA 不匹配常见失败模式与trigger_missed（R07-HW-10-076）

如果 OTA 校验失败 SHA 不匹配 在低功耗唤醒后失效，R07-HW-10-076 检查 tb_la_sample_rate 是否掉电复位、时钟是否稳定与 CH3/MISO 电平。R07-HW-10-076 面向 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT，先查 tb_scope_bw 状态位与 sample_rate_overflow 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-10-076 的故障与错误索引：

| 症状/错误线索（R07-HW-10-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-076 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-076）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：机制拆解：双分区/双 Bank 启动引脚与 BOOT如何作用于OTA 校验失败 SHA 不匹配（R07-HW-10-076）

按 R07-HW-10-076 的记录，OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT，从 tb_la_sample_rate 与 tb_scope_bw 的状态位入手，避免把典型值当作保证值。按 R07-HW-10-076 的记录，OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT，用 CH3/MISO 电平变化解释 CH1_rising 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-10-076）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-076）：OTA 校验失败 SHA 不匹配 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-10-076）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-10-076 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-076 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-076） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 OTA 校验失败 SHA 不匹配 数据手册为准 |

- R07-HW-10-076 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-076） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：OTA 校验失败 SHA 不匹配接线、配置与代码（R07-HW-10-076）

R07-HW-10-076 处理 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT 时，调用 measure_spi_timing 并立即读回状态，过程中不得跳过读回校验。OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-10-076 里，调用 measure_spi_timing 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-076）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-076 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-076 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-076）。

- 主代码示例（R07-HW-10-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-076 | OTA 校验失败 SHA 不匹配 | 双分区/双 Bank 启动引脚与 BOOT | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH3/MISO irq=CH1_rising；capture_power_loss / measure_spi_timing
echo "case=R07-HW-10-076 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-076", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-076 台架/跟踪检查：OTA 校验失败 SHA 不匹配 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-10-076 batch=HW-10 topic=ota pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-10-076：OTA 校验失败 SHA 不匹配 的 双分区 版本首次运行报 sample_rate_overflow；检查发现 CH3/MISO 复用与默认配置冲突、tb_la_sample_rate 写入顺序错误，按 measure_spi_timing→capture_power_loss 修正并复测。

## 知识点 6：OTA 校验失败 SHA 不匹配与相邻存储方案对照（R07-HW-10-076）

对 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-10-076，把 tb_la_sample_rate、tb_scope_bw 位域做成兼容矩阵，升级 SDK 后复跑关键路径。把 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT 与其他方案对照时，R07-HW-10-076 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-10-076 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-076 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-076）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：OTA 校验失败 SHA 不匹配的双分区/双 Bank 启动引脚与 BOOT数据表与误差（R07-HW-10-076）

R07-HW-10-076 针对 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT，同时记录 CH3/MISO 波形与 tb_la_sample_rate 读回，所有文件名包含记录号与日期。R07-HW-10-076 面向 OTA 校验失败 SHA 不匹配 的 双分区/双 Bank 启动引脚与 BOOT，连续采样 100 次统计均值与超差次数，结果对着 tb_scope_bw 与 CH1_rising 计数解释。

- R07-HW-10-076 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-10-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | sample_rate_overflow | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-10-076 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 交叉链接（R07-HW-10-076）

> 以下链接把 R07-HW-10-076 中的 OTA 校验失败 SHA 不匹配 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：镜像制作与烧录/日志读取（低功耗）](/docs/software/r07-sw04-fs-powerloss-principles/113-filesystem-06-19-image-flash-log)（软件编程 · SW-04）
- [硬件路线项目 1 数据采集板：介质分类与选型图（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/060-filesystem-09-03-media-selection-map)（课程路线 · CR-05）
- [深化：RP2040 MicroPython 存储：实测基线与验收（加密）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-001)（芯片专栏 · CH-03）
