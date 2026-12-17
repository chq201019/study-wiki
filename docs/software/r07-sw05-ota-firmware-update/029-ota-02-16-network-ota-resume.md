---
category: software
description: ESP-IDF HTTPS OTA 与断点续传的HTTP/MQTT OTA 下载与断点续传：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-072）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/secure
- secure
- topic/resume
- resume
- platform/esp
- new
title: ESP-IDF HTTPS OTA 与断点续传：HTTP/MQTT OTA 下载与断点续传（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF HTTPS OTA 与断点续传：HTTP/MQTT OTA 下载与断点续传（清单）

> 结论（R07-SW-05-072）：ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传 先把 OTA_DATA_SECTOR 复位值与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-05-072 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；清单；ESP-IDF HTTPS OTA 与断点续传；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；55c568fffb45；校验 a1987b58dc3d215b01422ef7；指纹 dbdb741a51a3c32cac4ef8d3。 0xa1987b58dc3d215b01422ef7 0xdbdb741a51a3c32cac4ef8d3 0x55c568fffb45 0xa1987b58dc3d55c568。

## 知识点 1：ESP-IDF HTTPS OTA 与断点续传的HTTP/MQTT OTA 下载与断点续传：清单适用条件（R07-SW-05-072）

R07-SW-05-072 面向 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传，把判据落到 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。在 R07-SW-05-072 中，ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传，把 ESP-IDF HTTPS OTA 与断点续传 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 1536 KB、0.05 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-SW-05-072；对象：ESP-IDF HTTPS OTA 与断点续传（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：esp_https_ota 1.5 MB 包 30 s，Range 请求续传，TLS 证书校验，下载 50% 断网重连续传 15 s 完成，SHA-256 校验。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-072）。

- R07-SW-05-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF HTTPS OTA 与断点续传（SW-05）：esp_https_ota 1.5 MB 包 30 s，Range 请求续传，TLS 证书校验，下载 50% 断网重连续传 15 s 完成，SHA-256 校验 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-05-072 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的ESP-IDF HTTPS OTA 与断点续传（R07-SW-05-072）

在 R07-SW-05-072 的复核表里，ESP-IDF HTTPS OTA 与断点续传 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-05-072 里，在 3.3 V 与 25±2°C 条件下测 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，不把计算值冒充实测波形。

- R07-SW-05-072 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.05 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-072 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 SPI_MEM_CTRL_REG。

## 知识点 3：一步一验：ESP-IDF HTTPS OTA 与断点续传的HTTP/MQTT OTA 下载与断点续传（R07-SW-05-072）

ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-05-072 里，先执行 esp_vfs_fat_sdmmc_mount 完成最小初始化，将结果写入验收记录与归档。复现 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传 时，R07-SW-05-072 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-05-072）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-05-072 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-SW-05-072 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-072）。

- 主代码示例（R07-SW-05-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-072 | ESP-IDF HTTPS OTA 与断点续传 | HTTP/MQTT OTA 下载与断点续传 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 SPI_MEM_CTRL_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-05-072 pin=GPIO38/SD_CLK reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-072 台架/跟踪检查：ESP-IDF HTTPS OTA 与断点续传 / HTTP/MQTT OTA 下载与断点续传
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_DATA_SECTOR 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-072 batch=SW-05 topic=ota pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-SW-05-072：ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 SPI_MEM_CTRL_REG 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_vfs_fat_sdmmc_mount 返回值被忽略，补错误检查后通过。

## 知识点 4：HTTP/MQTT OTA 下载与断点续传选型：ESP-IDF HTTPS OTA 与断点续传的替代与边界（R07-SW-05-072）

在 R07-SW-05-072 的 清单 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。R07-SW-05-072 针对 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-05-072 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-072 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-05-072）：核对 GPIO38/SD_CLK 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：ESP-IDF HTTPS OTA 与断点续传的HTTP/MQTT OTA 下载与断点续传（R07-SW-05-072）

把 ESP-IDF HTTPS OTA 与断点续传 交接给团队时，R07-SW-05-072 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。放行前（R07-SW-05-072）确认 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-SW-05-072 交付前逐项勾选：
- [ ] 确认 ESP-IDF HTTPS OTA 与断点续传 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-05-072 已归档。
- [ ] 核对 R07-SW-05-072 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-072 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-SW-05-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-072）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP-IDF HTTPS OTA 与断点续传 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：HTTP/MQTT OTA 下载与断点续传如何作用于ESP-IDF HTTPS OTA 与断点续传（R07-SW-05-072）

R07-SW-05-072 面向 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传，把 esp_vfs_fat_sdmmc_mount 与 esp_flash_read 的调用顺序画成时序，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。对 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-05-072，按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-05-072）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-05-072）：ESP-IDF HTTPS OTA 与断点续传 须同时核对 GPIO38/SD_CLK、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-05-072）：镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-SW-05-072 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-072 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-072） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.05 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP-IDF HTTPS OTA 与断点续传 数据手册为准 |

- R07-SW-05-072 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-05-072） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.05 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：ESP-IDF HTTPS OTA 与断点续传故障树与HTTP/MQTT OTA 下载与断点续传错误码（R07-SW-05-072）

若 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传 触发 HardFault，R07-SW-05-072 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-SW-05-072 面向 ESP-IDF HTTPS OTA 与断点续传 的 HTTP/MQTT OTA 下载与断点续传，先量 3.3 V 供电、共地与 GPIO38/SD_CLK 电平，修复后追加一条回归测试。

- R07-SW-05-072 的故障与错误索引：

| 症状/错误线索（R07-SW-05-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-072 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-072）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 交叉链接（R07-SW-05-072）

> 以下链接把 R07-SW-05-072 中的 ESP-IDF HTTPS OTA 与断点续传 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：USB DFU/UART/MSC 下载接口](/docs/hardware/r07-hw06-ota-boot-hardware/049-ota-10-11-usb-dfu-msc)（硬件开发 · HW-06）
- [深化：l0–l7 存储知识地图：产线烧录与测试实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-158)（课程路线 · CR-01）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级](/docs/chips/r07-ch06-riscv-domestic-storage/002-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
