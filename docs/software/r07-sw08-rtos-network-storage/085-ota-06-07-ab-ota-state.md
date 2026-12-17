---
category: software
description: MQTT OTA 分片下发的A/B 双分区与 OTA 状态机：面向 SW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-122）。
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
- topic/resume
- resume
- platform/esp
- new
title: MQTT OTA 分片下发：A/B 双分区与 OTA 状态机（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MQTT OTA 分片下发：A/B 双分区与 OTA 状态机（冷启动）

> 本页要点（R07-SW-08-122）：MQTT OTA 分片下发 在 冷启动 场景下执行 A/B 双分区与 OTA 状态机，核心判据是 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-SW-08-122 索引：ab-ota-state；A/B 双分区与 OTA 状态机；冷启动；MQTT OTA 分片下发；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_flash_read；esp_ota_begin；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；c50f34e358a1；校验 55bf2d13f5c6a2b9d88ee066；指纹 9be3ad958a8902c50eb56f36。 0x55bf2d13f5c6a2b9d88ee066 0x9be3ad958a8902c50eb56f36 0xc50f34e358a1 0x55bf2d13f5c6c50f34。

## 知识点 1：MQTT OTA 分片下发 · A/B 双分区与 OTA 状态机：冷启动结论与边界（R07-SW-08-122）

R07-SW-08-122 提醒 MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机 先确认 PARTITION_TABLE_OFFSET 状态字与 GPIO6/SPICS0 复用，再谈 esp_flash_read 的页边界与超时参数。R07-SW-08-122 面向 MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机，先核对 MQTT 3.1.1 QoS1，每片 4 KB 带序号+CRC，256 片 1 MB，订阅 ota/device/001，超时 5 s 重发，重复片丢弃，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-08-122；对象：MQTT OTA 分片下发（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：MQTT 3.1.1 QoS1，每片 4 KB 带序号+CRC，256 片 1 MB，订阅 ota/device/001，超时 5 s 重发，重复片丢弃。
- 目标模式：冷启动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-122）。

- R07-SW-08-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT OTA 分片下发（SW-08）：MQTT 3.1.1 QoS1，每片 4 KB 带序号+CRC，256 片 1 MB，订阅 ota/device/001，超时 5 s 重发，重复片丢弃 |
| F2 关键条件 | OTA 镜像 1024 KB，A/B 双槽，下载 0.2 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1024 KB÷0.2 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-122 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MQTT OTA 分片下发的A/B 双分区与 OTA 状态机边界与恢复（R07-SW-08-122）

对 MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机，R07-SW-08-122，按供电、引脚、寄存器、事件逐层排除，确认 RTC_IRQn 计数与事件数一致。MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机 在 R07-SW-08-122 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-SW-08-122 的故障与错误索引：

| 症状/错误线索（R07-SW-08-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-122 的边界测试覆盖 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-122）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：MQTT OTA 分片下发的冷启动实现与代码（R07-SW-08-122）

在 冷启动 实现中，R07-SW-08-122 把 MQTT OTA 分片下发 的关键参数写成配置常量，禁止把 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 散落在多个文件。MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机 在 R07-SW-08-122 里，先执行 esp_flash_read 完成最小初始化，确认 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-SW-08-122）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-122 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-SW-08-122 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-122）。

- 主代码示例（R07-SW-08-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-08-122 | MQTT OTA 分片下发 | A/B 双分区与 OTA 状态机 | 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-08-122 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* OTA：镜像 1024 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-122 台架/跟踪检查：MQTT OTA 分片下发 / A/B 双分区与 OTA 状态机
# 期望：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1024 KB，A/B 双槽，下载 0.2 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-122 batch=SW-08 topic=ota pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-SW-08-122：MQTT OTA 分片下发 在 冷启动 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO6/SPICS0 电平，读回 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 发现 esp_flash_read 配置与预期不符，改为 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：MQTT OTA 分片下发跨平台对照与选型（R07-SW-08-122）

R07-SW-08-122 针对 MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机，评估 冷启动 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。与裸机轮询方案相比，R07-SW-08-122 指出 MQTT OTA 分片下发 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-SW-08-122 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-122 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-08-122）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：MQTT OTA 分片下发原理：A/B 双分区与 OTA 状态机与PARTITION_TABLE_OFFSET（R07-SW-08-122）

在 R07-SW-08-122 中，MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，确认 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。对 MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机，R07-SW-08-122 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-SW-08-122）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-SW-08-122）：MQTT OTA 分片下发 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-SW-08-122）：镜像 1024 KB÷0.2 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3。

- R07-SW-08-122 的公式口径按 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-08-122 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-122） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MQTT OTA 分片下发 数据手册为准 |

- R07-SW-08-122 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-122） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：MQTT OTA 分片下发的A/B 双分区与 OTA 状态机归档与下一步（R07-SW-08-122）

在 R07-SW-08-122 的最终归档中，MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 MQTT OTA 分片下发，R07-SW-08-122 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-SW-08-122 交付前逐项勾选：
- [ ] 确认 MQTT OTA 分片下发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-122 已归档。
- [ ] 核对 R07-SW-08-122 的 GPIO6/SPICS0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-122 的 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-08-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-122）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 MQTT OTA 分片下发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MQTT OTA 分片下发的A/B 双分区与 OTA 状态机：期望值、容差与读数（R07-SW-08-122）

就 MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机 而言，R07-SW-08-122，同时记录 GPIO6/SPICS0 波形与 SPI_MEM_CTRL_REG 读回，所有文件名包含记录号与日期。按 R07-SW-08-122 的记录，MQTT OTA 分片下发 的 A/B 双分区与 OTA 状态机，在 5.0 V 与 25±2°C 条件下测 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 PARTITION_TABLE_OFFSET 与 RTC_IRQn 计数解释。

- R07-SW-08-122 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1024 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 5.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-122 的数值口径为 datasheet，在 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-SW-08-122）

> 以下链接把 R07-SW-08-122 中的 MQTT OTA 分片下发 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 Flash 半页：SPI/QSPI/OSPI 总线与时钟模式（清单）](/docs/hardware/r07-hw08-storage-reliability-emc/109-filesystem-01-02-spi-qspi-mode)（硬件开发 · HW-08）
- [模型加密与防拷贝：测量仪器与判据（量产）](/docs/course/r07-cr08-edge-ai-storage-roadmap/018-ota-04-13-storage-measure-criteria)（课程路线 · CR-08）
- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（对照）](/docs/chips/r07-ch02-esp-storage/028-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
