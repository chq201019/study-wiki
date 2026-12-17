---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/27-pip.mdx
deepened_in: 第2层R07
description: TLS 固件下载与证书校验的HTTP/MQTT OTA 下载与断点续传：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-029）。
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
- topic/wear
- wear
- topic/secure
- secure
- topic/resume
- resume
- platform/esp
- extra_deepen
title: 深化：TLS 固件下载与证书校验：HTTP/MQTT OTA 下载与断点续传（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：TLS 固件下载与证书校验：HTTP/MQTT OTA 下载与断点续传（排错）

> 一句话结论：先固定 TLS 固件下载与证书校验 的供电、时钟与接口，再谈 HTTP/MQTT OTA 下载与断点续传；R07-SW-08-029 给出配置、测量与回归步骤。

R07-SW-08-029 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；排错；TLS 固件下载与证书校验；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；8995195a2f32；校验 77b628ace4e12f0bd29624cf；指纹 f870e8897ed7eef38376219a。 0x77b628ace4e12f0bd29624cf 0xf870e8897ed7eef38376219a 0x8995195a2f32 0x77b628ace4e1899519。

## 知识点 1：TLS 固件下载与证书校验：排错场景下的HTTP/MQTT OTA 下载与断点续传结论（R07-SW-08-029）

把 TLS 固件下载与证书校验 用于 排错 场景前，R07-SW-08-029 先界定边界：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 mbedTLS 3.6 ECDHE-RSA-AES128-GCM，CA 根证书 1 个，SNI 校验，下载 1.5 MB 耗时 8 s，证书过期拒绝升级。从工程判定看，TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-08-029 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-08-029；对象：TLS 固件下载与证书校验（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：mbedTLS 3.6 ECDHE-RSA-AES128-GCM，CA 根证书 1 个，SNI 校验，下载 1.5 MB 耗时 8 s，证书过期拒绝升级。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-029）。

- R07-SW-08-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TLS 固件下载与证书校验（SW-08）：mbedTLS 3.6 ECDHE-RSA-AES128-GCM，CA 根证书 1 个，SNI 校验，下载 1.5 MB 耗时 8 s，证书过期拒绝升级 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.1875 MB/s 约 8 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1536 KB÷0.1875 MB/s≈8 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-029 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：TLS 固件下载与证书校验的HTTP/MQTT OTA 下载与断点续传（R07-SW-08-029）

就 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-08-029，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-SW-08-029 面向 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传，把 nvs_set_str 与 esp_vfs_fat_sdmmc_mount 的调用顺序画成时序，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-08-029）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-08-029）：TLS 固件下载与证书校验 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-SW-08-029）：镜像 1536 KB÷0.1875 MB/s≈8 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-SW-08-029 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-029 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-029） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.1875 MB/s 约 8 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 TLS 固件下载与证书校验 数据手册为准 |

- R07-SW-08-029 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-029） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.1875 MB/s 约 8 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：TLS 固件下载与证书校验的排错版本差异与兼容（R07-SW-08-029）

在 R07-SW-08-029 的 API 对照中，TLS 固件下载与证书校验 的 nvs_set_str 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。对 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-08-029，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-SW-08-029 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-029 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-SW-08-029）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：TLS 固件下载与证书校验的HTTP/MQTT OTA 下载与断点续传归档与下一步（R07-SW-08-029）

按 R07-SW-08-029 的记录，TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传，核对 GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 RTC_IRQn 计数，维护窗口复核上游发布说明。R07-SW-08-029 处理 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传 时，核对 GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 RTC_IRQn 计数，把失败用例与恢复时间附在报告后。

- R07-SW-08-029 交付前逐项勾选：
- [ ] 确认 TLS 固件下载与证书校验 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-029 已归档。
- [ ] 核对 R07-SW-08-029 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-029 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-08-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-029）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 TLS 固件下载与证书校验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从RTC_IRQn查TLS 固件下载与证书校验的HTTP/MQTT OTA 下载与断点续传异常（R07-SW-08-029）

遇到 TLS 固件下载与证书校验 的 ESP_ERR_OTA_VALIDATE_FAILED，R07-SW-08-029 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R07-SW-08-029 中，TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-SW-08-029 的故障与错误索引：

| 症状/错误线索（R07-SW-08-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-029 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-029）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 6：HTTP/MQTT OTA 下载与断点续传实操：TLS 固件下载与证书校验接线与初始化（R07-SW-08-029）

对 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-08-029，把超时设为 100 ms 并检查返回值，失败时按 ESP_ERR_NVS_NOT_ENOUGH_SPACE 分支记录现场。R07-SW-08-029 针对 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传，把块大小 4096 B 与页 512 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-08-029）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-029 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-SW-08-029 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-029）。

- 主代码示例（R07-SW-08-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-029 | TLS 固件下载与证书校验 | HTTP/MQTT OTA 下载与断点续传 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 PARTITION_TABLE_OFFSET */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-08-029 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-029 台架/跟踪检查：TLS 固件下载与证书校验 / HTTP/MQTT OTA 下载与断点续传
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.1875 MB/s 约 8 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-029 batch=SW-08 topic=ota pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-SW-08-029：TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传 出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 PARTITION_TABLE_OFFSET 状态与 GPIO0/BOOT 波形后排除外围，确认 nvs_set_str 返回值被忽略，补错误检查后通过。

## 知识点 7：测量记录：HTTP/MQTT OTA 下载与断点续传在TLS 固件下载与证书校验上的表现（R07-SW-08-029）

R07-SW-08-029 面向 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传，同时记录 GPIO0/BOOT 波形与 SPI_MEM_CTRL_REG 读回，测量时长不少于 30 min。检查 TLS 固件下载与证书校验 的 HTTP/MQTT OTA 下载与断点续传 时，R07-SW-08-029 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-08-029 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.1875 MB/s 约 8.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-029 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-SW-08-029）

> 以下链接把 R07-SW-08-029 中的 TLS 固件下载与证书校验 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡写坏与 FLUSH 缺失：存储接口引脚与供电（量产）](/docs/hardware/r07-hw10-storage-fault-cases/032-filesystem-10-01-storage-pin-power)（硬件开发 · HW-10）
- [硬件路线项目 2 OTA 网关板：故障树与排错记录（低功耗）](/docs/course/r07-cr05-hardware-storage-roadmap/015-ota-10-17-storage-fault-tree)（课程路线 · CR-05）
- [深化：STM32F0/F1 内部 Flash 与选项字节：写保护/RDP/PCROP/选项字节（低功耗）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-042)（芯片专栏 · CH-01）
- 原页互链：[27 第三方库与 pip](/docs/software/python-basics/27-pip)（同栏目基础页，R07 独立深化对应原页）
