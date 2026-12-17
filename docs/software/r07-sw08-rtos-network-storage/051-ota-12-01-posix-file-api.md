---
category: software
description: Linux swupdate 与 MQTT 触发的POSIX/stdio 文件 API 与错误处理：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-088）。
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
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/linux
- new
title: Linux swupdate 与 MQTT 触发：POSIX/stdio 文件 API 与错误处理（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux swupdate 与 MQTT 触发：POSIX/stdio 文件 API 与错误处理（高速）

> 记录 R07-SW-08-088：SW-08 的 Linux swupdate 与 MQTT 触发 在 POSIX/stdio 文件 API 与错误处理 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-SW-08-088 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；高速；Linux swupdate 与 MQTT 触发；BOOTCOUNT_ENV；UBI_PEB_HDR；mount；fw_setenv；/dev/ubi0；mmc_irq；ENOSPC；5a930419cea4；校验 f09c6917234c7cf4dc1a61c7；指纹 9fde42bf2e3815cc7ea48797。 0xf09c6917234c7cf4dc1a61c7 0x9fde42bf2e3815cc7ea48797 0x5a930419cea4 0xf09c6917234c5a9304。

## 知识点 1：POSIX/stdio 文件 API 与错误处理落点：Linux swupdate 与 MQTT 触发判定口径（R07-SW-08-088）

R07-SW-08-088 面向 Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理，以 3.3 V 供电与 UBI_PEB_HDR 状态为起判条件，与 ENOSPC 的恢复路径一并检查。在 R07-SW-08-088 中，Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理，先固定 /dev/ubi0 电平与 BOOTCOUNT_ENV 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-08-088；对象：Linux swupdate 与 MQTT 触发（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、BOOTCOUNT_ENV 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-088）。

- R07-SW-08-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate 与 MQTT 触发（SW-08）：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 UBI_PEB_HDR；接口调用 mount / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-08-088 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux swupdate 与 MQTT 触发原理：POSIX/stdio 文件 API 与错误处理与UBI_PEB_HDR（R07-SW-08-088）

在 R07-SW-08-088 中，Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理，把 MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制 映射到块设备接口，把结论写进 F6 公式行与基线表。按 R07-SW-08-088 的记录，Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理，把 MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-08-088）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-08-088）：Linux swupdate 与 MQTT 触发 须同时核对 /dev/ubi0、BOOTCOUNT_ENV 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-08-088）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-SW-08-088 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-088 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-088） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux swupdate 与 MQTT 触发 数据手册为准 |

- R07-SW-08-088 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-08-088） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：Linux swupdate 与 MQTT 触发：故障定位与保护动作（R07-SW-08-088）

在 R07-SW-08-088 中，Linux swupdate 与 MQTT 触发 的 ENOSPC 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。按 R07-SW-08-088 的记录，Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理，先量 3.3 V 供电、共地与 /dev/ubi0 电平，记录恢复时间与损失数据范围。

- R07-SW-08-088 的故障与错误索引：

| 症状/错误线索（R07-SW-08-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-088 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-088）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 4：一步一验：Linux swupdate 与 MQTT 触发的POSIX/stdio 文件 API 与错误处理（R07-SW-08-088）

为复现 R07-SW-08-088，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 UBI_PEB_HDR 状态变化。R07-SW-08-088 处理 Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理 时，把超时设为 100 ms 并检查返回值，完成后用 EUCLEAN 注入边界测试。

- 可复现步骤（R07-SW-08-088）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-08-088 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、UBI_PEB_HDR，调用 mount 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-SW-08-088 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-088）。

- 主代码示例（R07-SW-08-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-08-088 | Linux swupdate 与 MQTT 触发 | POSIX/stdio 文件 API 与错误处理 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=mmc_irq；mount / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-SW-08-088 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-08-088.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-08-088.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-08-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-088 台架/跟踪检查：Linux swupdate 与 MQTT 触发 / POSIX/stdio 文件 API 与错误处理
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-088 batch=SW-08 topic=ota pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-08-088：高速 验证中 Linux swupdate 与 MQTT 触发 触发“ENOSPC”；现场先量 3.3 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：Linux swupdate 与 MQTT 触发的POSIX/stdio 文件 API 与错误处理归档与下一步（R07-SW-08-088）

R07-SW-08-088 处理 Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。对 Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理，R07-SW-08-088，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-08-088 交付前逐项勾选：
- [ ] 确认 Linux swupdate 与 MQTT 触发 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-08-088 已归档。
- [ ] 核对 R07-SW-08-088 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-088 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-08-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-088）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate 与 MQTT 触发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux swupdate 与 MQTT 触发的高速版本差异与兼容（R07-SW-08-088）

从 高速 角度看，R07-SW-08-088 认为 Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。就 Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-08-088，评估 高速 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-08-088 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-088 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-08-088）：核对 /dev/ubi0 复用、BOOTCOUNT_ENV/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：Linux swupdate 与 MQTT 触发的POSIX/stdio 文件 API 与错误处理（R07-SW-08-088）

对 Linux swupdate 与 MQTT 触发 做拉偏，R07-SW-08-088 把供电调到 3.3 V 的 ±10%、负载按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。在 R07-SW-08-088 中，Linux swupdate 与 MQTT 触发 的 POSIX/stdio 文件 API 与错误处理 读数同时导出 CSV 与截图，文件名包含记录号、日期与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- R07-SW-08-088 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-088 的数值口径为 calculated，在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 交叉链接（R07-SW-08-088）

> 以下链接把 R07-SW-08-088 中的 Linux swupdate 与 MQTT 触发 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 存储入门：卡检测/写保护/热插拔 ESD（回滚）](/docs/hardware/r07-hw01-storage-board-intro/066-eeprom-09-08-cd-wp-esd)（硬件开发 · HW-01）
- [硬件路线第 7 站 EMC/ESD：坏块与磨损实验（验收）](/docs/course/r07-cr05-hardware-storage-roadmap/025-filesystem-07-09-badblock-wear-lab)（课程路线 · CR-05）
- [HC32F460 内部 Flash 与 QSPI：QSPI 内存映射与 XIP（满盘）](/docs/chips/r07-ch06-riscv-domestic-storage/041-spi-flash-07-12-qspi-xip-map)（芯片专栏 · CH-06）
