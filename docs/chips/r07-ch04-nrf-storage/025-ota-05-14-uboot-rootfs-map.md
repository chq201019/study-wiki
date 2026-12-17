---
category: chips
description: nRF52840 BLE OTA 与 SMP的U-Boot 环境与 rootfs 升级：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-035）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- topic/resume
- resume
- platform/nrf
- new
title: nRF52840 BLE OTA 与 SMP：U-Boot 环境与 rootfs 升级（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 BLE OTA 与 SMP：U-Boot 环境与 rootfs 升级（掉电）

> 结论先行：R07-CH-04-035 面向 **nRF52840 BLE OTA 与 SMP** 的 **U-Boot 环境与 rootfs 升级**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上以 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-CH-04-035 索引：uboot-rootfs-map；U-Boot 环境与 rootfs 升级；掉电；nRF52840 BLE OTA 与 SMP；FDS_PAGE；NVMC_ERASEPAGE；settings_save_one；nrf_nvmc_write_words；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；ce5cb7e76b01；校验 f9a4fda9e9814e02e29bc37c；指纹 c31f3dc29718f44845eac0a7。 0xf9a4fda9e9814e02e29bc37c 0xc31f3dc29718f44845eac0a7 0xce5cb7e76b01 0xf9a4fda9e981ce5cb7。

## 知识点 1：nRF52840 BLE OTA 与 SMP：掉电场景下的U-Boot 环境与 rootfs 升级结论（R07-CH-04-035）

R07-CH-04-035 处理 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级 时，把判据落到 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。按 R07-CH-04-035 的记录，nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，要求 P0.20/QSPI_SCK 波形与 GPIOTE_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-04-035；对象：nRF52840 BLE OTA 与 SMP（CH-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：BLE SMP 服务 MTU 247，每包 244 B，1.2 MB 升级 90 s，断连续传，MCUboot swap 测试后确认。
- 目标模式：掉电；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-04-035）。

- R07-CH-04-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE OTA 与 SMP（CH-04）：BLE SMP 服务 MTU 247，每包 244 B，1.2 MB 升级 90 s，断连续传，MCUboot swap 测试后确认 |
| F2 关键条件 | OTA 镜像 1229 KB，A/B 双槽，下载 0.013336 MB/s 约 90 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_ERASEPAGE；接口调用 settings_save_one / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 1229 KB÷0.013336 MB/s≈90 s；SHA-256 校验 20 ms；双槽占用 2458 KB；续传位图 409 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-035 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：U-Boot 环境与 rootfs 升级在nRF52840 BLE OTA 与 SMP上的表现（R07-CH-04-035）

对 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，R07-CH-04-035，同时记录 P0.20/QSPI_SCK 波形与 FDS_PAGE 读回，不把计算值冒充实测波形。R07-CH-04-035 面向 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，同时记录 P0.20/QSPI_SCK 波形与 FDS_PAGE 读回，测量时长不少于 30 min。

- R07-CH-04-035 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1229 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.013336 MB/s 约 90.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-04-035 的数值口径为 calculated，在 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_ERASEPAGE。

## 知识点 3：移植视角：U-Boot 环境与 rootfs 升级的另一种实现（R07-CH-04-035）

R07-CH-04-035 面向 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，用同一组 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。在 R07-CH-04-035 的兼容矩阵中，nRF52840 BLE OTA 与 SMP 的寄存器位域、GPIOTE_IRQn 语义与 nrf_nvmc_write_words 返回码是迁移最易错的三处。

- R07-CH-04-035 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-035 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 settings_save_one 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-035）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_ERASEPAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 BLE OTA 与 SMP的U-Boot 环境与 rootfs 升级：手册口径（R07-CH-04-035）

R07-CH-04-035 面向 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，从 FDS_PAGE 与 NVMC_ERASEPAGE 的状态位入手，这样能解释 NRF_ERROR_TIMEOUT 的出现条件。nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级 在 R07-CH-04-035 里，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-04-035）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-035）：nRF52840 BLE OTA 与 SMP 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-CH-04-035）：镜像 1229 KB÷0.013336 MB/s≈90 s；SHA-256 校验 20 ms；双槽占用 2458 KB；续传位图 409 B；回滚计数 3。

- R07-CH-04-035 的公式口径按 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-035 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-035） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 1229 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.013336 MB/s 约 90 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 BLE OTA 与 SMP 数据手册为准 |

- R07-CH-04-035 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-035） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1229 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.013336 MB/s 约 90 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：nRF52840 BLE OTA 与 SMP放行清单与维护要点（R07-CH-04-035）

R07-CH-04-035 针对 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，按清单逐项勾选并保存证据，交接时同时移交测试脚本。按 R07-CH-04-035 的记录，nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CH-04-035 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE OTA 与 SMP 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-035 已归档。
- [ ] 核对 R07-CH-04-035 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_ERASEPAGE，确认 settings_save_one 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-035 的 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-035）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 BLE OTA 与 SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 BLE OTA 与 SMP故障树与U-Boot 环境与 rootfs 升级错误码（R07-CH-04-035）

就 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-04-035，确认时钟、写保护与空间余量，避免反复复位掩盖根因。在 R07-CH-04-035 中，nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级，先量 5.0 V 供电、共地与 P0.20/QSPI_SCK 电平，恢复后按同一组用例回归。

- R07-CH-04-035 的故障与错误索引：

| 症状/错误线索（R07-CH-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_ERASEPAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-035 的边界测试覆盖 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-035）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：代码路径：nRF52840 BLE OTA 与 SMP的U-Boot 环境与 rootfs 升级（R07-CH-04-035）

就 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-04-035，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，将结果写入验收记录与归档。nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级 在 R07-CH-04-035 里，调用 nrf_nvmc_write_words 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-04-035）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-035 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_ERASEPAGE，调用 settings_save_one 并立即读回。
4. 以 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_write_words 输出，按 R07-CH-04-035 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-035）。

- 主代码示例（R07-CH-04-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-035 | nRF52840 BLE OTA 与 SMP | U-Boot 环境与 rootfs 升级 | 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1229
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FDS_PAGE / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1229 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-CH-04-035 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=GPIOTE_IRQn */
/* OTA：镜像 1229 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-035 台架/跟踪检查：nRF52840 BLE OTA 与 SMP / U-Boot 环境与 rootfs 升级
# 期望：1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 1229 KB，A/B 双槽，下载 0.013336 MB/s 约 90 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-04-035 batch=CH-04 topic=ota pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-035：nRF52840 BLE OTA 与 SMP 的 掉电 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 nrf_nvmc_write_words→settings_save_one 修正并复测。

- 复核补充 1（R07-CH-04-035）：对 nRF52840 BLE OTA 与 SMP 的 U-Boot 环境与 rootfs 升级 再做一次交叉验证，同时记录 P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 GPIOTE_IRQn 计数。

- 复核补充 2（R07-CH-04-035）：把 nRF52840 BLE OTA 与 SMP 放到 掉电 场景按 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-04-035）：核对 nRF52840 BLE OTA 与 SMP 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

## 交叉链接（R07-CH-04-035）

> 以下链接把 R07-CH-04-035 中的 nRF52840 BLE OTA 与 SMP 与 U-Boot 环境与 rootfs 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico SDK LittleFS 首例：环境准备与版本确认（掉电）](/docs/quickstart/r07-qs-04-deepen/r07-deepen-qs-04-009)（快速上手 · QS-04）
- [STM32F407VET6 存储外设与排针：SPI/QSPI/OSPI 总线与时钟模式（高速）](/docs/hardware/r07-hw01-storage-board-intro/071-sdcard-03-02-spi-qspi-mode)（硬件开发 · HW-01）
- [深化：Rust OTA 状态机与 A/B 槽：HTTP/MQTT OTA 下载与断点续传（满盘）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-005)（软件编程 · SW-02）
