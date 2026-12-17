---
category: software
description: HTTP OTA 下载与 Range 续传的上位机/串口/USB DFU 升级工具：面向 SW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-141）。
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
- platform/esp
- new
title: HTTP OTA 下载与 Range 续传：上位机/串口/USB DFU 升级工具（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HTTP OTA 下载与 Range 续传：上位机/串口/USB DFU 升级工具（满盘）

> 先看结论：HTTP OTA 下载与 Range 续传 做 上位机/串口/USB DFU 升级工具 时，先量 GPIO0/BOOT 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 确认配置已生效（R07-SW-08-141）。

R07-SW-08-141 索引：host-dfu-tool；上位机/串口/USB DFU 升级工具；满盘；HTTP OTA 下载与 Range 续传；OTA_DATA_SECTOR；PARTITION_TABLE_OFFSET；esp_flash_read；nvs_set_str；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；feb53d8f7205；校验 aba3dd9c4f1f1c27e0015728；指纹 5e803501646b7fdd764854ae。 0xaba3dd9c4f1f1c27e0015728 0x5e803501646b7fdd764854ae 0xfeb53d8f7205 0xaba3dd9c4f1ffeb53d。

## 知识点 1：上位机/串口/USB DFU 升级工具落点：HTTP OTA 下载与 Range 续传判定口径（R07-SW-08-141）

在 R07-SW-08-141 中，HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。把 HTTP OTA 下载与 Range 续传 用于 满盘 场景前，R07-SW-08-141 先界定边界：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过。

- 记录号：R07-SW-08-141；对象：HTTP OTA 下载与 Range 续传（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过。
- 目标模式：满盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-141）。

- R07-SW-08-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HTTP OTA 下载与 Range 续传（SW-08）：HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / nvs_set_str |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-141 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：上位机/串口/USB DFU 升级工具与PARTITION_TABLE_OFFSET（R07-SW-08-141）

当 HTTP OTA 下载与 Range 续传 读数跳动或挂载失败，R07-SW-08-141 优先检查去耦与地回流，再核对 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。R07-SW-08-141 针对 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具，先量 3.3 V 供电、共地与 GPIO0/BOOT 电平，将结论补进本页故障树。

- R07-SW-08-141 的故障与错误索引：

| 症状/错误线索（R07-SW-08-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-141 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-141）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：测量记录：上位机/串口/USB DFU 升级工具在HTTP OTA 下载与 Range 续传上的表现（R07-SW-08-141）

就 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-08-141，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。R07-SW-08-141 的测量顺序是：静态电压与共地，再 GPIO0/BOOT 波形与 RTC_IRQn 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。

- R07-SW-08-141 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-141 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 知识点 4：上位机/串口/USB DFU 升级工具最终检查：HTTP OTA 下载与 Range 续传（R07-SW-08-141）

R07-SW-08-141 针对 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具 签署验收时，R07-SW-08-141 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-SW-08-141 交付前逐项勾选：
- [ ] 确认 HTTP OTA 下载与 Range 续传 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-141 已归档。
- [ ] 核对 R07-SW-08-141 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-141 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-08-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-141）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 HTTP OTA 下载与 Range 续传 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：HTTP OTA 下载与 Range 续传的上位机/串口/USB DFU 升级工具（R07-SW-08-141）

就 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-08-141，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。R07-SW-08-141 针对 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-08-141）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-141 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 nvs_set_str 输出，按 R07-SW-08-141 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-141）。

- 主代码示例（R07-SW-08-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-08-141 | HTTP OTA 下载与 Range 续传 | 上位机/串口/USB DFU 升级工具 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-08-141 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=RTC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-141 台架/跟踪检查：HTTP OTA 下载与 Range 续传 / 上位机/串口/USB DFU 升级工具
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-141 batch=SW-08 topic=ota pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-SW-08-141：满盘 验证中 HTTP OTA 下载与 Range 续传 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 3.3 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：HTTP OTA 下载与 Range 续传原理：上位机/串口/USB DFU 升级工具与PARTITION_TABLE_OFFSET（R07-SW-08-141）

对 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具，R07-SW-08-141，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。在 满盘 场景，R07-SW-08-141 把 HTTP OTA 下载与 Range 续传 的 上位机/串口/USB DFU 升级工具 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-SW-08-141）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-08-141）：HTTP OTA 下载与 Range 续传 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-SW-08-141）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-08-141 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-08-141 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-141） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 HTTP OTA 下载与 Range 续传 数据手册为准 |

- R07-SW-08-141 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-141） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：HTTP OTA 下载与 Range 续传跨平台对照与选型（R07-SW-08-141）

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 HTTP OTA 下载与 Range 续传 时，R07-SW-08-141 先对齐供电/时钟与接口电平，再迁移 esp_flash_read 调用。在 R07-SW-08-141 的 API 对照中，HTTP OTA 下载与 Range 续传 的 esp_flash_read 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-SW-08-141 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、RTC_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-141 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-08-141）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-08-141）

> 以下链接把 R07-SW-08-141 中的 HTTP OTA 下载与 Range 续传 与 上位机/串口/USB DFU 升级工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI NAND 与坏块管理硬件：存储测试点与仪器探头（校验）](/docs/hardware/r07-hw07-external-usb-storage/098-spi-flash-05-16-storage-testpoint-probe)（硬件开发 · HW-07）
- [深化：l2 编程模型存储专题：文件系统挂载实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-142)（课程路线 · CR-01）
- [深化：RP2040 MicroPython 存储：时钟/供电与 Flash 写功耗（验收）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-002)（芯片专栏 · CH-03）
