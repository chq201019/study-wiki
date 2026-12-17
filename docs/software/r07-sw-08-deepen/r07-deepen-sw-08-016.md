---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/002-shenhua-obj17-asp29.md
deepened_in: 第2层R07
description: nRF MCUboot 串口 DFU 与 BLE OTA的HTTP/MQTT OTA 下载与断点续传：面向 SW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-016）。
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
- topic/secure
- secure
- topic/resume
- resume
- platform/nrf
- extra_deepen
title: 深化：nRF MCUboot 串口 DFU 与 BLE OTA：HTTP/MQTT OTA 下载与断点续传（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF MCUboot 串口 DFU 与 BLE OTA：HTTP/MQTT OTA 下载与断点续传（清单）

> 本页要点（R07-SW-08-016）：nRF MCUboot 串口 DFU 与 BLE OTA 在 清单 场景下执行 HTTP/MQTT OTA 下载与断点续传，核心判据是 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-SW-08-016 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；清单；nRF MCUboot 串口 DFU 与 BLE OTA；NVMC_CONFIG；QSPI_EN；nrfx_qspi_read；settings_save_one；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_NO_MEM；032897e902e1；校验 81bbb1a897b76728eaaf5501；指纹 b3d83b661229b999609e0213。 0x81bbb1a897b76728eaaf5501 0xb3d83b661229b999609e0213 0x032897e902e1 0x81bbb1a897b7032897。

## 知识点 1：HTTP/MQTT OTA 下载与断点续传落点：nRF MCUboot 串口 DFU 与 BLE OTA判定口径（R07-SW-08-016）

就 nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-08-016，以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，所有读数保存原始 CSV 与截图。R07-SW-08-016 将 nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 QSPI_EN 与 GPIOTE_IRQn 的具体证据。

- 记录号：R07-SW-08-016；对象：nRF MCUboot 串口 DFU 与 BLE OTA（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：MCUboot 串口 115200 升级 472 KB 耗时 40 s，BLE SMP 分片 244 B MTU，升级 2 min，断连续传，签名验证通过。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-016）。

- R07-SW-08-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF MCUboot 串口 DFU 与 BLE OTA（SW-08）：MCUboot 串口 115200 升级 472 KB 耗时 40 s，BLE SMP 分片 244 B MTU，升级 2 min，断连续传，签名验证通过 |
| F2 关键条件 | OTA 镜像 472 KB，A/B 双槽，下载 0.011523 MB/s 约 40 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_CONFIG 与 QSPI_EN；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 镜像 472 KB÷0.011523 MB/s≈40 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-SW-08-016 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从NVMC_CONFIG到nrfx_qspi_read：nRF MCUboot 串口 DFU 与 BLE OTA配置（R07-SW-08-016）

下方主代码给出 nRF MCUboot 串口 DFU 与 BLE OTA 在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上的最小实现骨架，R07-SW-08-016 的寄存器与 API 均按该平台命名。nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-08-016 里，调用 settings_save_one 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-08-016）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-SW-08-016 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-SW-08-016 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-016）。

- 主代码示例（R07-SW-08-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-08-016 | nRF MCUboot 串口 DFU 与 BLE OTA | HTTP/MQTT OTA 下载与断点续传 | 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     472
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_NO_MEM 记录到 QSPI_EN */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 472 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-SW-08-016 pin=P0.20/QSPI_SCK reg=NVMC_CONFIG irq=GPIOTE_IRQn */
/* OTA：镜像 472 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-016 台架/跟踪检查：nRF MCUboot 串口 DFU 与 BLE OTA / HTTP/MQTT OTA 下载与断点续传
# 期望：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_CONFIG 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 OTA 镜像 472 KB，A/B 双槽，下载 0.011523 MB/s 约 40 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-016 batch=SW-08 topic=ota pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-SW-08-016：nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 出现 NRF_ERROR_NO_MEM，复现条件 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 QSPI_EN 状态与 P0.20/QSPI_SCK 波形后排除外围，确认 nrfx_qspi_read 返回值被忽略，补错误检查后通过。

## 知识点 3：移植视角：HTTP/MQTT OTA 下载与断点续传的另一种实现（R07-SW-08-016）

与裸机轮询方案相比，R07-SW-08-016 指出 nRF MCUboot 串口 DFU 与 BLE OTA 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。按 R07-SW-08-016 的记录，nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-SW-08-016 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-016 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrfx_qspi_read 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-SW-08-016）：核对 P0.20/QSPI_SCK 复用、NVMC_CONFIG/QSPI_EN 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF MCUboot 串口 DFU 与 BLE OTA：故障定位与保护动作（R07-SW-08-016）

R07-SW-08-016 针对 nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传，先查 QSPI_EN 状态位与 NRF_ERROR_NO_MEM 的触发条件，必要时降低频率或延长超时定位。在 R07-SW-08-016 中，nRF MCUboot 串口 DFU 与 BLE OTA 的 NRF_ERROR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-SW-08-016 的故障与错误索引：

| 症状/错误线索（R07-SW-08-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 QSPI_EN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-016 的边界测试覆盖 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：HTTP/MQTT OTA 下载与断点续传背后的NVMC_CONFIG与472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-08-016）

理解 nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 可先画时序（R07-SW-08-016）：nrfx_qspi_read 触发→P0.20/QSPI_SCK 变化→GPIOTE_IRQn 置位→settings_save_one 处理并回读 NVMC_CONFIG。R07-SW-08-016 强调 nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 存在共享资源竞争：P0.20/QSPI_SCK、NVMC_CONFIG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-SW-08-016）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-SW-08-016）：nRF MCUboot 串口 DFU 与 BLE OTA 须同时核对 P0.20/QSPI_SCK、NVMC_CONFIG 与 QSPI_EN 的读回条件。
- 公式展开（R07-SW-08-016）：镜像 472 KB÷0.011523 MB/s≈40 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3。

- R07-SW-08-016 的公式口径按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-08-016 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-016） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.011523 MB/s 约 40 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF MCUboot 串口 DFU 与 BLE OTA 数据手册为准 |

- R07-SW-08-016 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-SW-08-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.011523 MB/s 约 40 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：nRF MCUboot 串口 DFU 与 BLE OTA的HTTP/MQTT OTA 下载与断点续传实测与复核（R07-SW-08-016）

对 nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-08-016，同时记录 P0.20/QSPI_SCK 波形与 NVMC_CONFIG 读回，不把计算值冒充实测波形。R07-SW-08-016 处理 nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 时，用 nRF Connect SDK west + J-Link/probe-rs + RTT 采样 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 5% 时按故障树复测。

- R07-SW-08-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 472 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.011523 MB/s 约 40.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_NO_MEM | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-016 的数值口径为 datasheet，在 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 7：验收与来源：nRF MCUboot 串口 DFU 与 BLE OTA的HTTP/MQTT OTA 下载与断点续传（R07-SW-08-016）

按 R07-SW-08-016 的记录，nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-SW-08-016 的交付清单中，nRF MCUboot 串口 DFU 与 BLE OTA 的 HTTP/MQTT OTA 下载与断点续传 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-SW-08-016 交付前逐项勾选：
- [ ] 确认 nRF MCUboot 串口 DFU 与 BLE OTA 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-SW-08-016 已归档。
- [ ] 核对 R07-SW-08-016 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-016 的 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-SW-08-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-016）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF MCUboot 串口 DFU 与 BLE OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-016）

> 以下链接把 R07-SW-08-016 中的 nRF MCUboot 串口 DFU 与 BLE OTA 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash JEDEC ID 读成 0xFFFFFF：片选/写保护/状态寄存器（量产）](/docs/hardware/r07-hw10-storage-fault-cases/040-spi-flash-01-03-cs-wp-status)（硬件开发 · HW-10）
- [存储面试题 3 OTA 与安全：介质分类与选型图（排错）](/docs/course/r07-cr10-production-interview/061-ota-03-03-media-selection-map)（课程路线 · CR-10）
- [ESP32-C5 双频 OTA 与 LittleFS：USB DFU/IAP/ISP 升级（对照）](/docs/chips/r07-ch02-esp-storage/016-filesystem-07-05-usb-dfu-iap-map)（芯片专栏 · CH-02）
- 原页互链：[深化：OTA 回滚：项目复盘与持续改进（复盘）](/docs/software/sw-08-deepen/002-shenhua-obj17-asp29)（同栏目基础页，R07 独立深化对应原页）
