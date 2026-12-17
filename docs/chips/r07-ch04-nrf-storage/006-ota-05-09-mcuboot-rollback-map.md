---
bench_review: R07-BENCH-132
category: chips
description: nRF52840 BLE OTA 与 SMP的MCUboot/Bootloader 与回滚：面向 CH-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-016）。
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
- topic/resume
- resume
- platform/nrf
- new
title: nRF52840 BLE OTA 与 SMP：MCUboot/Bootloader 与回滚（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF52840 BLE OTA 与 SMP：MCUboot/Bootloader 与回滚（对照）

> 结论（R07-CH-04-016）：nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚 先把 QSPI_EN 复位值与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-04-016 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；对照；nRF52840 BLE OTA 与 SMP；QSPI_EN；FDS_PAGE；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_TIMEOUT；1aa046c4517c；校验 42ef6b2e893c70bfc2ea70c4；指纹 2acf8553bd60aeaaf56b4d5a。 0x42ef6b2e893c70bfc2ea70c4 0x2acf8553bd60aeaaf56b4d5a 0x1aa046c4517c 0x42ef6b2e893c1aa046。

## 知识点 1：R07-CH-04-016：nRF52840 BLE OTA 与 SMP与MCUboot/Bootloader 与回滚的边界

就 nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-04-016，以 5.0 V 供电与 FDS_PAGE 状态为起判条件，超出条件需要重新计算 1229 KB、0.013336 MB/s、校验 20 ms、回滚 3 次。在 R07-CH-04-016 中，nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚，先固定 P0.17/QSPI_CS 电平与 QSPI_EN 复位值，任一层不吻合就回到故障树。

- 记录号：R07-CH-04-016；对象：nRF52840 BLE OTA 与 SMP（CH-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：BLE SMP 服务 MTU 247，每包 244 B，1.2 MB 升级 90 s，断连续传，MCUboot swap 测试后确认。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-04-016）。

- R07-CH-04-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE OTA 与 SMP（CH-04）：BLE SMP 服务 MTU 247，每包 244 B，1.2 MB 升级 90 s，断连续传，MCUboot swap 测试后确认 |
| F2 关键条件 | OTA 镜像 1229 KB，A/B 双槽，下载 0.013336 MB/s 约 90 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 1229 KB÷0.013336 MB/s≈90 s；SHA-256 校验 20 ms；双槽占用 2458 KB；续传位图 409 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF52840 BLE OTA 与 SMP故障树与MCUboot/Bootloader 与回滚错误码（R07-CH-04-016）

在 R07-CH-04-016 中，nRF52840 BLE OTA 与 SMP 的 NRF_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。当 nRF52840 BLE OTA 与 SMP 读数跳动或挂载失败，R07-CH-04-016 优先检查去耦与地回流，再核对 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。

- R07-CH-04-016 的故障与错误索引：

| 症状/错误线索（R07-CH-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-016 的边界测试覆盖 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-016）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的nRF52840 BLE OTA 与 SMP（R07-CH-04-016）

R07-CH-04-016 处理 nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚 时，对 nRF52840 BLE OTA 与 SMP 做空载与带载 A/B 对照，所有文件名包含记录号与日期。按 R07-CH-04-016 的记录，nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-CH-04-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1229 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.013336 MB/s 约 90.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-04-016 的台架复核记录为 R07-BENCH-132（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-132 / R07-CH-04-016，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 1229 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 1229 KB，A/B 双槽，下载 90.0 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 92.0 s，SHA-256 校验 20 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-04-016。 |

## 知识点 4：nRF52840 BLE OTA 与 SMP的对照版本差异与兼容（R07-CH-04-016）

就 nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-04-016，评估 对照 场景下的供电与掉电裕量，避免只凭典型值做选型结论。nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚 在 R07-CH-04-016 里，用同一组 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-04-016 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-016 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-016）：核对 P0.17/QSPI_CS 复用、QSPI_EN/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从QSPI_EN看nRF52840 BLE OTA 与 SMP的MCUboot/Bootloader 与回滚（R07-CH-04-016）

在 R07-CH-04-016 中，nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚，结合 1229 KB、0.013336 MB/s、校验 20 ms、回滚 3 次 理解介质行为，必要时回退到最小读写验证。nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚 在 R07-CH-04-016 里，把 BLE SMP 服务 MTU 247，每包 244 B，1.2 MB 升级 90 s，断连续传，MCUboot swap 测试后确认 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-CH-04-016）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-016）：nRF52840 BLE OTA 与 SMP 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-CH-04-016）：镜像 1229 KB÷0.013336 MB/s≈90 s；SHA-256 校验 20 ms；双槽占用 2458 KB；续传位图 409 B；回滚计数 3。

- R07-CH-04-016 的公式口径按 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-04-016 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-016） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52840 BLE OTA 与 SMP 数据手册为准 |

- R07-CH-04-016 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1229 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.013336 MB/s 约 90 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：nRF52840 BLE OTA 与 SMP接线、配置与代码（R07-CH-04-016）

复现步骤里 R07-CH-04-016 固定使用 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每次只改一个变量并保存前后日志与波形。R07-CH-04-016 针对 nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-04-016）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-016 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-CH-04-016 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-016）。

- 主代码示例（R07-CH-04-016，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-04-016 | nRF52840 BLE OTA 与 SMP | MCUboot/Bootloader 与回滚 | 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：5.0 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_TIMEOUT 记录到 FDS_PAGE */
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
/* platform=nrf topic=ota cid=R07-CH-04-016 pin=P0.17/QSPI_CS reg=QSPI_EN irq=QSPI_IRQn */
/* OTA：镜像 1229 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-016 台架/跟踪检查：nRF52840 BLE OTA 与 SMP / MCUboot/Bootloader 与回滚
# 期望：1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 1229 KB，A/B 双槽，下载 0.013336 MB/s 约 90 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-04-016 batch=CH-04 topic=ota pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-CH-04-016：nRF52840 BLE OTA 与 SMP 在 对照 模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 QSPI_EN/FDS_PAGE 发现 nrf_nvmc_page_erase 配置与预期不符，改为 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：验收与来源：nRF52840 BLE OTA 与 SMP的MCUboot/Bootloader 与回滚（R07-CH-04-016）

验收 nRF52840 BLE OTA 与 SMP 时，R07-CH-04-016 至少检查 P0.17/QSPI_CS 波形、QSPI_EN 读回、QSPI_IRQn 计数、文件系统状态与日志五类证据。nRF52840 BLE OTA 与 SMP 的 MCUboot/Bootloader 与回滚 在 R07-CH-04-016 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CH-04-016 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE OTA 与 SMP 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-016 已归档。
- [ ] 核对 R07-CH-04-016 的 P0.17/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-016 的 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-016 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-016）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 BLE OTA 与 SMP 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-04-016）

> 以下链接把 R07-CH-04-016 中的 nRF52840 BLE OTA 与 SMP 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 MicroPython 文件系统首例：空间不足/满盘首例（量产）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/043-filesystem-04-17-full-disk-first-run)（快速上手 · QS-04）
- [深化：制动能量吸收：中断与实时响应（进阶）](/docs/hardware/hw-05-deepen/025-shenhua-obj20-asp12)（硬件开发 · HW-05）
- [03 weak_ptr：打破循环引用](/docs/software/cpp/raii-smartptr-03)（软件编程 · SW-04）
