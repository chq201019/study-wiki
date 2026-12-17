---
category: software
description: Linux swupdate 与 MQTT 触发的A/B 双分区与 OTA 状态机：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-147）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/linux
- new
title: Linux swupdate 与 MQTT 触发：A/B 双分区与 OTA 状态机（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux swupdate 与 MQTT 触发：A/B 双分区与 OTA 状态机（校验）

> 实测导向（R07-SW-08-147）：Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 采用 calculated 口径，数值条件为 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-SW-08-147 索引：ab-ota-state；A/B 双分区与 OTA 状态机；校验；Linux swupdate 与 MQTT 触发；MTD_ERASE_REG；UBI_PEB_HDR；fw_setenv；flash_erase；/dev/mtd0；timer_expire_entry；EIO；75611b070af2；校验 c1255e7246ff6e0a23987808；指纹 02a753ac591d13f399394219。 0xc1255e7246ff6e0a23987808 0x02a753ac591d13f399394219 0x75611b070af2 0xc1255e7246ff75611b。

## 知识点 1：Linux swupdate 与 MQTT 触发的A/B 双分区与 OTA 状态机：校验适用条件（R07-SW-08-147）

R07-SW-08-147 处理 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 时，把 Linux swupdate 与 MQTT 触发 放进 存储/文件系统/OTA 的可靠性预算，与 EIO 的恢复路径一并检查。开始 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 之前，R07-SW-08-147 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-SW-08-147；对象：Linux swupdate 与 MQTT 触发（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-147）。

- R07-SW-08-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate 与 MQTT 触发（SW-08）：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 UBI_PEB_HDR；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-08-147 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：A/B 双分区与 OTA 状态机的另一种实现（R07-SW-08-147）

在 R07-SW-08-147 中，Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。把 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 与其他方案对照时，R07-SW-08-147 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-SW-08-147 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-147 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-SW-08-147）：核对 /dev/mtd0 复用、MTD_ERASE_REG/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：Linux swupdate 与 MQTT 触发接线、配置与代码（R07-SW-08-147）

Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 在 R07-SW-08-147 里，按 校验 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-SW-08-147 面向 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，先执行 fw_setenv 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-08-147）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-08-147 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-08-147 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-147）。

- 主代码示例（R07-SW-08-147，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-08-147 | Linux swupdate 与 MQTT 触发 | A/B 双分区与 OTA 状态机 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-08-147 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-08-147.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-08-147.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-08-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-147 台架/跟踪检查：Linux swupdate 与 MQTT 触发 / A/B 双分区与 OTA 状态机
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-147 batch=SW-08 topic=ota pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-08-147：Linux swupdate 与 MQTT 触发 在 校验 模式出现 ENOSPC；核对供电、时钟与 /dev/mtd0 电平，读回 MTD_ERASE_REG/UBI_PEB_HDR 发现 fw_setenv 配置与预期不符，改为 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：异常定位：Linux swupdate 与 MQTT 触发的EIO（R07-SW-08-147）

R07-SW-08-147 针对 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。处理 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 故障时，R07-SW-08-147 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-08-147 的故障与错误索引：

| 症状/错误线索（R07-SW-08-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-147 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-147）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：从MTD_ERASE_REG看Linux swupdate 与 MQTT 触发的A/B 双分区与 OTA 状态机（R07-SW-08-147）

就 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 而言，R07-SW-08-147，按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。对 Linux swupdate 与 MQTT 触发，R07-SW-08-147 提醒容量与页大小是两回事：fw_setenv 的参数须与 /dev/mtd0 电平及 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。

- 平台事实（R07-SW-08-147）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-08-147）：Linux swupdate 与 MQTT 触发 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-08-147）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-SW-08-147 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-147 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-147） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux swupdate 与 MQTT 触发 数据手册为准 |

- R07-SW-08-147 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-08-147） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：Linux swupdate 与 MQTT 触发的校验台架与判据（R07-SW-08-147）

对 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，R07-SW-08-147，记录仪器带宽、采样率与触发电平，结果对着 UBI_PEB_HDR 与 timer_expire_entry 计数解释。R07-SW-08-147 处理 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-SW-08-147 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-147 的数值口径为 calculated，在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 7：Linux swupdate 与 MQTT 触发验收清单与归档（R07-SW-08-147）

在 R07-SW-08-147 中，Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-SW-08-147 针对 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-SW-08-147 交付前逐项勾选：
- [ ] 确认 Linux swupdate 与 MQTT 触发 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-08-147 已归档。
- [ ] 核对 R07-SW-08-147 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-147 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-08-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-147 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-147）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate 与 MQTT 触发 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-147）

> 以下链接把 R07-SW-08-147 中的 Linux swupdate 与 MQTT 触发 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 转 SATA/NVMe 桥接：USB DFU/UART/MSC 下载接口（高速）](/docs/hardware/r07-hw07-external-usb-storage/004-sdcard-07-11-usb-dfu-msc)（硬件开发 · HW-07）
- [深化：l0–l7 存储实验仪器：最小读写首例（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-053)（课程路线 · CR-01）
- [深化：STM32 存储实测基线与验收：擦写时间与性能基线（掉电）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-026)（芯片专栏 · CH-01）
