---
category: reference
description: 看门狗复位与 OTA 时序的OTA API 与镜像头表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- reference
- rf-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- platform/bench
- new
title: 看门狗复位与 OTA 时序：OTA API 与镜像头表（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗复位与 OTA 时序：OTA API 与镜像头表（坏块）

> 适用边界：讨论看门狗复位与 OTA 时序的 OTA API 与镜像头表，OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

 索引：ota-api-header-table；OTA API 与镜像头表；坏块；看门狗复位与 OTA 时序；tb_scope_bw；tb_la_sample_rate；capture_power_loss；export_csv；CH3/MISO；CH3_falling；probe_ground_loop；17802ffc2563；校验 5e62d66f00b5284da32a886b；指纹 80701ae23ce3ec9807cd4423。0x5e62d66f00b5284da32a886b 0x80701ae23ce3ec9807cd4423 0x17802ffc2563 0x5e62d66f00b517802f。

## 知识点 1：看门狗复位与 OTA 时序与OTA API 与镜像头表的边界

 处理看门狗复位与 OTA 时序的 OTA API 与镜像头表时，把看门狗复位与 OTA 时序放进存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.009766 MB/s、校验 20 ms、回滚 3 次。就看门狗复位与 OTA 时序的 OTA API 与镜像头表而言，把 OTA API 与镜像头表拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：；对象：看门狗复位与 OTA 时序（RF-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗复位与 OTA 时序（RF-07）：IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：看门狗复位与 OTA 时序的OTA API 与镜像头表

 面向看门狗复位与 OTA 时序的 OTA API 与镜像头表，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次写入 tb_scope_bw 与 tb_la_sample_rate，将结果写入验收记录与归档。就看门狗复位与 OTA 时序的 OTA API 与镜像头表而言，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 capture_power_loss 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 看门狗复位与 OTA 时序 | OTA API 与镜像头表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/MISO irq=CH3_falling；capture_power_loss / export_csv
echo "case= bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：看门狗复位与 OTA 时序 / OTA API 与镜像头表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=RF-07 topic=ota pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场：看门狗复位与 OTA 时序的坏块版本首次运行报 probe_ground_loop；检查发现 CH3/MISO 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 export_csv→capture_power_loss 修正并复测。

## 知识点 3：看门狗复位与 OTA 时序的OTA API 与镜像头表数据表与误差

就看门狗复位与 OTA 时序的 OTA API 与镜像头表而言，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。验收看门狗复位与 OTA 时序的 OTA API 与镜像头表时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.009766 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | probe_ground_loop | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 4：看门狗复位与 OTA 时序验收清单与归档

 针对看门狗复位与 OTA 时序的 OTA API 与镜像头表，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。在中，看门狗复位与 OTA 时序的 OTA API 与镜像头表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- 交付前逐项勾选：
- [ ] 确认看门狗复位与 OTA 时序型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号已归档。
- [ ] 核对的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 capture_power_loss 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成坏块边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向看门狗复位与 OTA 时序的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从CH3_falling查看门狗复位与 OTA 时序的OTA API 与镜像头表异常

在的故障树中，看门狗复位与 OTA 时序的 OTA API 与镜像头表失败分为无响应、超时、校验失败、空间不足与保护误触发五类。就看门狗复位与 OTA 时序的 OTA API 与镜像头表而言，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：公式与事实：看门狗复位与 OTA 时序的OTA API 与镜像头表

对看门狗复位与 OTA 时序的 OTA API 与镜像头表，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。对看门狗复位与 OTA 时序的 OTA API 与镜像头表，把执行链拆成供电与时钟、tb_scope_bw 配置、export_csv 读写逻辑与 CH3_falling 通知四段。

- 平台事实：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口：看门狗复位与 OTA 时序须同时核对 CH3/MISO、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开：镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以看门狗复位与 OTA 时序数据手册为准 |

- 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：移植视角：OTA API 与镜像头表的另一种实现

在的兼容矩阵中，看门狗复位与 OTA 时序的寄存器位域、CH3_falling 语义与 export_csv 返回码是迁移最易错的三处。对看门狗复位与 OTA 时序的 OTA API 与镜像头表，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次用例做移植回归，兼容 probe_ground_loop 的错误处理语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 capture_power_loss 与 probe_ground_loop。

- 兼容提醒：核对 CH3/MISO 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的看门狗复位与 OTA 时序与 OTA API 与镜像头表放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 本页学什么 · 调试与优化](/docs/hardware/linux/debug-01)（硬件开发 · HW-04）
- [Rust 固件包解析与签名验证：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-013)（软件编程 · SW-02）
- [边缘 AI 固件 OTA：学习目标与先修评估（压测）](/docs/course/r07-cr08-edge-ai-storage-roadmap/069-ota-05-01-storage-goals-prereq)（课程路线 · CR-08）

---

**上一篇**：[eMMC HS200/HS400 时序：OTA API 与镜像头表（回滚）](./029-sdcard-07-08-ota-api-header-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI 模式 0/3 与采样边沿：时序与数据手册参数表（量产）](./031-spi-flash-02-10-timing-datasheet-table.md)
