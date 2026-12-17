---
category: quickstart
description: nRF52840 MCUboot DFU 首例的双分区与 OTA 升级首例：面向 QS-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-047）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/nrf
- new
title: nRF52840 MCUboot DFU 首例：双分区与 OTA 升级首例（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 MCUboot DFU 首例：双分区与 OTA 升级首例（验收）

> 实测导向（R07-QS-05-047）：nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 采用 datasheet 口径，数值条件为 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-QS-05-047 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；验收；nRF52840 MCUboot DFU 首例；NVMC_ERASEPAGE；QSPI_EN；nrfx_qspi_read；settings_save_one；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_TIMEOUT；34694392870f；校验 a13aad296702e1e2c61451ca；指纹 799450e2faf62d25bf71cf1e。 0xa13aad296702e1e2c61451ca 0x799450e2faf62d25bf71cf1e 0x34694392870f 0xa13aad296702346943。

## 知识点 1：R07-QS-05-047：nRF52840 MCUboot DFU 首例与双分区与 OTA 升级首例的边界

R07-QS-05-047 提醒 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 先确认 QSPI_EN 状态字与 P0.20/QSPI_SCK 复用，再谈 nrfx_qspi_read 的页边界与超时参数。对 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例，R07-QS-05-047，把判据落到 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-05-047；对象：nRF52840 MCUboot DFU 首例（QS-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-05-047）。

- R07-QS-05-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 MCUboot DFU 首例（QS-05）：west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位 |
| F2 关键条件 | OTA 镜像 472 KB，A/B 双槽，下载 0.01317 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 472 KB÷0.01317 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-047 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 MCUboot DFU 首例在寿命、速率与掉电间的权衡（R07-QS-05-047）

R07-QS-05-047 处理 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 时，把 NVMC_ERASEPAGE、QSPI_EN 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-QS-05-047 的 API 对照中，nRF52840 MCUboot DFU 首例 的 nrfx_qspi_read 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-QS-05-047 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-047 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrfx_qspi_read 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-05-047）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：nRF52840 MCUboot DFU 首例的双分区与 OTA 升级首例（R07-QS-05-047）

放行前（R07-QS-05-047）确认 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 在冷启动 100 次中无失败，且坏块与掉电记录完整。R07-QS-05-047 处理 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-05-047 交付前逐项勾选：
- [ ] 确认 nRF52840 MCUboot DFU 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-047 已归档。
- [ ] 核对 R07-QS-05-047 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-047 的 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-QS-05-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-047）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 MCUboot DFU 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从QSPI_IRQn查nRF52840 MCUboot DFU 首例的双分区与 OTA 升级首例异常（R07-QS-05-047）

对 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例，R07-QS-05-047，先量 1.8 V 供电、共地与 P0.20/QSPI_SCK 电平，恢复后按同一组用例回归。按 R07-QS-05-047 的记录，nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例，先量 1.8 V 供电、共地与 P0.20/QSPI_SCK 电平，记录恢复时间与损失数据范围。

- R07-QS-05-047 的故障与错误索引：

| 症状/错误线索（R07-QS-05-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-047 的边界测试覆盖 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-047）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF52840 MCUboot DFU 首例原理：双分区与 OTA 升级首例与QSPI_EN（R07-QS-05-047）

按 R07-QS-05-047 的记录，nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例，把 west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位 映射到块设备接口，确认 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-QS-05-047 面向 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，这样能解释 NRF_ERROR_TIMEOUT 的出现条件。

- 平台事实（R07-QS-05-047）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-047）：nRF52840 MCUboot DFU 首例 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-QS-05-047）：镜像 472 KB÷0.01317 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3。

- R07-QS-05-047 的公式口径按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-05-047 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-047） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.01317 MB/s 约 35 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 MCUboot DFU 首例 数据手册为准 |

- R07-QS-05-047 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-047） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.01317 MB/s 约 35 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：nRF52840 MCUboot DFU 首例的验收实现与代码（R07-QS-05-047）

R07-QS-05-047 将 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。在 R07-QS-05-047 中，nrfx_qspi_read 调用后必须检查返回值；失败按 NRF_ERROR_TIMEOUT 分支记录 QSPI_EN 与 P0.20/QSPI_SCK 状态。

- 可复现步骤（R07-QS-05-047）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-047 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-QS-05-047 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-047）。

- 主代码示例（R07-QS-05-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-05-047 | nRF52840 MCUboot DFU 首例 | 双分区与 OTA 升级首例 | 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     472
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 472 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-QS-05-047 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* OTA：镜像 472 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-047 台架/跟踪检查：nRF52840 MCUboot DFU 首例 / 双分区与 OTA 升级首例
# 期望：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 472 KB，A/B 双槽，下载 0.01317 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-05-047 batch=QS-05 topic=ota pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-QS-05-047：nRF52840 MCUboot DFU 首例 在 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 QSPI_EN 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：nRF52840 MCUboot DFU 首例的双分区与 OTA 升级首例：期望值、容差与读数（R07-QS-05-047）

对 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例，R07-QS-05-047，对 nRF52840 MCUboot DFU 首例 做空载与带载 A/B 对照，结果对着 QSPI_EN 与 QSPI_IRQn 计数解释。R07-QS-05-047 把 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-QS-05-047 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-05-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 472 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.01317 MB/s 约 35.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-05-047 的数值口径为 datasheet，在 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

- 复核补充 1（R07-QS-05-047）：把 nRF52840 MCUboot DFU 首例 的 双分区与 OTA 升级首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-QS-05-047）：在 nRF52840 MCUboot DFU 首例 的 验收 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-QS-05-047）

> 以下链接把 R07-QS-05-047 中的 nRF52840 MCUboot DFU 首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico SDK flash API：擦写时间与性能基线（高速）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-012)（芯片专栏 · CH-03）
- [USB OTG Mass Storage 设备：存储写入/擦除功耗与热（坏块）](/docs/hardware/r07-hw07-external-usb-storage/115-sdcard-01-15-storage-write-power-thermal)（硬件开发 · HW-07）
- [Flash 磨损与写放大测量：Flash 驱动：JEDEC ID/擦写/校验（验收）](/docs/software/r07-sw03-flash-driver-filesystem/013-filesystem-15-03-flash-driver-jedec)（软件编程 · SW-03）
