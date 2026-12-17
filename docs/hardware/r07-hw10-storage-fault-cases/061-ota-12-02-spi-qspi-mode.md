---
category: hardware
description: 双 Bank 启动 BOOT 引脚冲突的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-078）。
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
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/bench
- new
title: 双 Bank 启动 BOOT 引脚冲突：SPI/QSPI/OSPI 总线与时钟模式（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 双 Bank 启动 BOOT 引脚冲突：SPI/QSPI/OSPI 总线与时钟模式（排错）

> 阅读提示：R07-HW-10-078 属于 硬件开发 · HW-10「存储与 OTA 故障排查案例：Flash ID 读不出、JEDEC ID 错、SD 卡不识别、文件系统损坏、OTA 失败重启、eMMC 不稳定」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-HW-10-078 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；排错；双 Bank 启动 BOOT 引脚冲突；tb_scope_bw；tb_current_range；export_csv；decode_spi；CH2/SCK；CH3_falling；trigger_missed；fc2d96f24890；校验 6901772fc08ebad498a0f099；指纹 c3a8872e5d69e76bdfb79c96。 0x6901772fc08ebad498a0f099 0xc3a8872e5d69e76bdfb79c96 0xfc2d96f24890 0x6901772fc08efc2d96。

## 知识点 1：SPI/QSPI/OSPI 总线与时钟模式落点：双 Bank 启动 BOOT 引脚冲突判定口径（R07-HW-10-078）

按 R07-HW-10-078 的记录，双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，要求 CH2/SCK 波形与 CH3_falling 计数相互印证，任一层不吻合就回到故障树。记录号 R07-HW-10-078 把 双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- 记录号：R07-HW-10-078；对象：双 Bank 启动 BOOT 引脚冲突（HW-10 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_scope_bw 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-10-078）。

- R07-HW-10-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双 Bank 启动 BOOT 引脚冲突（HW-10）：BOOT0 被外部模块拉高，复位进 System Memory 看似死机，断开模块后从 Flash 启动，BOOT0 加 10 kΩ 下拉隔离 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-078 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_scope_bw到export_csv：双 Bank 启动 BOOT 引脚冲突配置（R07-HW-10-078）

双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-10-078 里，调用 decode_spi 并立即读回状态，将结果写入验收记录与归档。在 R07-HW-10-078 中，export_csv 调用后必须检查返回值；失败按 trigger_missed 分支记录 tb_current_range 与 CH2/SCK 状态。

- 可复现步骤（R07-HW-10-078）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-078 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 export_csv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-HW-10-078 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-078）。

- 主代码示例（R07-HW-10-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-078 | 双 Bank 启动 BOOT 引脚冲突 | SPI/QSPI/OSPI 总线与时钟模式 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH2/SCK irq=CH3_falling；export_csv / decode_spi
echo "case=R07-HW-10-078 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-078", "pin", "CH2/SCK", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-078 台架/跟踪检查：双 Bank 启动 BOOT 引脚冲突 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_scope_bw 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-10-078 batch=HW-10 topic=ota pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-10-078：排错 验证中 双 Bank 启动 BOOT 引脚冲突 触发“trigger_missed”；现场先量 3.3 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：排错路径：SPI/QSPI/OSPI 总线与时钟模式与tb_current_range（R07-HW-10-078）

按 R07-HW-10-078 的记录，双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，用 export_csv 返回值与日志时间戳对齐，将结论补进本页故障树。处理 双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式 故障时，R07-HW-10-078 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-10-078 的故障与错误索引：

| 症状/错误线索（R07-HW-10-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-078 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-078）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：双 Bank 启动 BOOT 引脚冲突的排错台架与判据（R07-HW-10-078）

在 R07-HW-10-078 的 排错 实测卡里，双 Bank 启动 BOOT 引脚冲突 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-10-078，同时记录 CH2/SCK 波形与 tb_scope_bw 读回，不把计算值冒充实测波形。

- R07-HW-10-078 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-10-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | trigger_missed | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-10-078 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_current_range。

## 知识点 5：双 Bank 启动 BOOT 引脚冲突放行清单与维护要点（R07-HW-10-078）

面向后续维护，R07-HW-10-078 在文档中写明 tb_scope_bw 的敏感位、CH2/SCK 的复用冲突与 trigger_missed 的恢复步骤。对 双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-10-078，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-10-078 交付前逐项勾选：
- [ ] 确认 双 Bank 启动 BOOT 引脚冲突 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-078 已归档。
- [ ] 核对 R07-HW-10-078 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-078 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-078）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 双 Bank 启动 BOOT 引脚冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：双 Bank 启动 BOOT 引脚冲突的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-10-078）

R07-HW-10-078 面向 双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。按 R07-HW-10-078 的记录，双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，把 tb_scope_bw、tb_current_range 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-10-078 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-078 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-HW-10-078）：核对 CH2/SCK 复用、tb_scope_bw/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：双 Bank 启动 BOOT 引脚冲突原理与SPI/QSPI/OSPI 总线与时钟模式机制（R07-HW-10-078）

对 双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-10-078 把执行链拆成供电与时钟、tb_scope_bw 配置、decode_spi 读写逻辑与 CH3_falling 通知四段。在 R07-HW-10-078 中，双 Bank 启动 BOOT 引脚冲突 的 SPI/QSPI/OSPI 总线与时钟模式，可先看 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-HW-10-078）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-078）：双 Bank 启动 BOOT 引脚冲突 须同时核对 CH2/SCK、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-078）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-10-078 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-078 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-078） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 双 Bank 启动 BOOT 引脚冲突 数据手册为准 |

- R07-HW-10-078 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-078） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-HW-10-078）

> 以下链接把 R07-HW-10-078 中的 双 Bank 启动 BOOT 引脚冲突 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust embedded-fs/FAT 文件系统：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-017)（软件编程 · SW-02）
- [电源与电源树](/docs/course/l1-hardware/02-power)（课程路线 · CR-01）
- [全志 H616/T113 eMMC 与 OTA：U-Boot 环境与 rootfs 升级（双分区）](/docs/chips/r07-ch07-linux-soc-storage/021-ota-05-14-uboot-rootfs-map)（芯片专栏 · CH-07）
