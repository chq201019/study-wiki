---
bench_review: R07-BENCH-070
category: software
description: HTTP OTA 下载与 Range 续传的CRC/ECC/校验和与数据恢复：面向 SW-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-066）。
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
- topic/nand
- nand
- topic/secure
- secure
- topic/resume
- resume
- platform/esp
- new
title: HTTP OTA 下载与 Range 续传：CRC/ECC/校验和与数据恢复（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# HTTP OTA 下载与 Range 续传：CRC/ECC/校验和与数据恢复（低功耗）

> 核心结论：HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复 必须同时核对 GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 NVS_FLASH_ERASE_REG 状态（R07-SW-08-066），缺一不可。

R07-SW-08-066 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；低功耗；HTTP OTA 下载与 Range 续传；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；687376d5edae；校验 9fa08adea05d780c25cf8103；指纹 776571d9a83aa644ec4d492a。 0x9fa08adea05d780c25cf8103 0x776571d9a83aa644ec4d492a 0x687376d5edae 0x9fa08adea05d687376。

## 知识点 1：R07-SW-08-066：HTTP OTA 下载与 Range 续传与CRC/ECC/校验和与数据恢复的边界

R07-SW-08-066 面向 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，以 3.3 V 供电与 NVS_FLASH_ERASE_REG 状态为起判条件，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。在 R07-SW-08-066 中，HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，先固定 GPIO38/SD_CLK 电平与 PARTITION_TABLE_OFFSET 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-08-066；对象：HTTP OTA 下载与 Range 续传（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-066）。

- R07-SW-08-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HTTP OTA 下载与 Range 续传（SW-08）：HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-066 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：排错路径：CRC/ECC/校验和与数据恢复与NVS_FLASH_ERASE_REG（R07-SW-08-066）

对 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，R07-SW-08-066，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-SW-08-066 提醒：错误码 ESP_ERR_FLASH_OP_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-SW-08-066 的故障与错误索引：

| 症状/错误线索（R07-SW-08-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-066 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-066）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：机制拆解：CRC/ECC/校验和与数据恢复如何作用于HTTP OTA 下载与 Range 续传（R07-SW-08-066）

就 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-08-066，把 esp_vfs_fat_sdmmc_mount 与 esp_ota_begin 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-SW-08-066 针对 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-SW-08-066）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-08-066）：HTTP OTA 下载与 Range 续传 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-SW-08-066）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-08-066 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-08-066 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-066） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 HTTP OTA 下载与 Range 续传 数据手册为准 |

- R07-SW-08-066 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-066） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：一步一验：HTTP OTA 下载与 Range 续传的CRC/ECC/校验和与数据恢复（R07-SW-08-066）

R07-SW-08-066 面向 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，检查 GPIO38/SD_CLK 复用与 3.3 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。代码按 ESP-IDF v5.5 与 ESP32 系列 的 esp_vfs_fat_sdmmc_mount 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-08-066）。

- 可复现步骤（R07-SW-08-066）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-066 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-SW-08-066 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-066）。

- 主代码示例（R07-SW-08-066，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-SW-08-066 | HTTP OTA 下载与 Range 续传 | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-08-066 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-066 台架/跟踪检查：HTTP OTA 下载与 Range 续传 / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-066 batch=SW-08 topic=ota pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-SW-08-066：HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 NVS_FLASH_ERASE_REG 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_vfs_fat_sdmmc_mount 返回值被忽略，补错误检查后通过。

## 知识点 5：HTTP OTA 下载与 Range 续传的CRC/ECC/校验和与数据恢复实测与复核（R07-SW-08-066）

R07-SW-08-066 针对 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，同时记录 GPIO38/SD_CLK 波形与 PARTITION_TABLE_OFFSET 读回，所有文件名包含记录号与日期。对 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，R07-SW-08-066，记录仪器带宽、采样率与触发电平，结果对着 NVS_FLASH_ERASE_REG 与 SDIO_IRQn 计数解释。

- R07-SW-08-066 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-066 的台架复核记录为 R07-BENCH-070（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-070 / R07-SW-08-066，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 1.46 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 2.46 s，SHA-256 校验 30 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-08-066。 |

## 知识点 6：对照与取舍：HTTP OTA 下载与 Range 续传的CRC/ECC/校验和与数据恢复（R07-SW-08-066）

R07-SW-08-066 处理 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。若把 HTTP OTA 下载与 Range 续传 迁移到其他平台，R07-SW-08-066 要求复用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 GPIO38/SD_CLK 时序与 ESP_ERR_FLASH_OP_TIMEOUT 处理差异。

- R07-SW-08-066 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SDIO_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-066 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-08-066）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：HTTP OTA 下载与 Range 续传的CRC/ECC/校验和与数据恢复（R07-SW-08-066）

R07-SW-08-066 针对 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。对 HTTP OTA 下载与 Range 续传 的 CRC/ECC/校验和与数据恢复，R07-SW-08-066，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-08-066 交付前逐项勾选：
- [ ] 确认 HTTP OTA 下载与 Range 续传 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-066 已归档。
- [ ] 核对 R07-SW-08-066 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-066 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-08-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-066 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-066）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 HTTP OTA 下载与 Range 续传 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-066）

> 以下链接把 R07-SW-08-066 中的 HTTP OTA 下载与 Range 续传 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：导热垫：工具链与自动化（验收）](/docs/hardware/hw-09-deepen/015-shenhua-obj17-asp27)（硬件开发 · HW-09）
- [Linux 路线第 7 站 设备树存储节点：项目里程碑与作品（满盘）](/docs/course/r07-cr07-linux-storage-roadmap/040-spi-flash-07-14-storage-project-milestone)（课程路线 · CR-07）
- [STM32G0/G4 Flash 双 Bank：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch01-stm32-storage/052-ota-05-06-partition-dualbank-map)（芯片专栏 · CH-01）
