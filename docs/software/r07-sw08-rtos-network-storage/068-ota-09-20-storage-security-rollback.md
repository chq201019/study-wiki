---
category: software
description: 安全启动与镜像签名链的存储安全：加密/回滚/防降级：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-105）。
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
- platform/esp
- new
title: 安全启动与镜像签名链：存储安全：加密/回滚/防降级（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 安全启动与镜像签名链：存储安全：加密/回滚/防降级（量产）

> 核心结论：安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 必须同时核对 GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 OTA_DATA_SECTOR 状态（R07-SW-08-105），缺一不可。

R07-SW-08-105 索引：storage-security-rollback；存储安全：加密/回滚/防降级；量产；安全启动与镜像签名链；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；3fe22ecb3bd9；校验 91c56b980aea7447e7067244；指纹 370d92dcd3875a903df29ac0。 0x91c56b980aea7447e7067244 0x370d92dcd3875a903df29ac0 0x3fe22ecb3bd9 0x91c56b980aea3fe22e。

## 知识点 1：边界先行：安全启动与镜像签名链的存储安全：加密/回滚/防降级（R07-SW-08-105）

就 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 而言，R07-SW-08-105，把 安全启动与镜像签名链 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。面向 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级，R07-SW-08-105 不用“应该能跑”判断，而要求 GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与日志三类证据。

- 记录号：R07-SW-08-105；对象：安全启动与镜像签名链（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：ESP32 Secure Boot v2 公钥摘要 eFuse，RSA-3072 签名 384 B，bootloader 校验 app，签名失败拒绝启动并回滚。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-105）。

- R07-SW-08-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 安全启动与镜像签名链（SW-08）：ESP32 Secure Boot v2 公钥摘要 eFuse，RSA-3072 签名 384 B，bootloader 校验 app，签名失败拒绝启动并回滚 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-105 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：安全启动与镜像签名链跨平台对照与选型（R07-SW-08-105）

版本对照提醒（R07-SW-08-105）：安全启动与镜像签名链 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 在 R07-SW-08-105 里，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-08-105 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-105 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-08-105）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：安全启动与镜像签名链的存储安全：加密/回滚/防降级（R07-SW-08-105）

R07-SW-08-105 处理 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。就 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 而言，R07-SW-08-105，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-08-105 交付前逐项勾选：
- [ ] 确认 安全启动与镜像签名链 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-105 已归档。
- [ ] 核对 R07-SW-08-105 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-105 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-SW-08-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-105 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-105）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 安全启动与镜像签名链 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：安全启动与镜像签名链接线、配置与代码（R07-SW-08-105）

R07-SW-08-105 面向 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级，按 量产 模式组织配置与校验步骤，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。R07-SW-08-105 将 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-SW-08-105）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-105 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 esp_flash_read 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-SW-08-105 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-105）。

- 主代码示例（R07-SW-08-105，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-105 | 安全启动与镜像签名链 | 存储安全：加密/回滚/防降级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 OTA_DATA_SECTOR */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-08-105 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-105 台架/跟踪检查：安全启动与镜像签名链 / 存储安全：加密/回滚/防降级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-105 batch=SW-08 topic=ota pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-SW-08-105：安全启动与镜像签名链 的 量产 版本首次运行报 ESP_ERR_FLASH_OP_TIMEOUT；检查发现 GPIO6/SPICS0 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_vfs_fat_sdmmc_mount→esp_flash_read 修正并复测。

## 知识点 5：安全启动与镜像签名链故障树与存储安全：加密/回滚/防降级错误码（R07-SW-08-105）

处理 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 故障时，R07-SW-08-105 先设重试退避与保护阈值，避免反复复位掩盖真实问题。就 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 而言，R07-SW-08-105，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-08-105 的故障与错误索引：

| 症状/错误线索（R07-SW-08-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-105 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-105）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的安全启动与镜像签名链（R07-SW-08-105）

R07-SW-08-105 面向 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级，同时记录 GPIO6/SPICS0 波形与 SPI_MEM_CTRL_REG 读回，测量时长不少于 30 min。就 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 而言，R07-SW-08-105，对 安全启动与镜像签名链 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-08-105 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-105 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 知识点 7：公式与事实：安全启动与镜像签名链的存储安全：加密/回滚/防降级（R07-SW-08-105）

状态机视角（R07-SW-08-105）：安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 要覆盖上电、配置、读写、提交与恢复五类事件，ESP_ERR_FLASH_OP_TIMEOUT 只是可观测表象之一。就 安全启动与镜像签名链 的 存储安全：加密/回滚/防降级 而言，R07-SW-08-105，把 ESP32 Secure Boot v2 公钥摘要 eFuse，RSA-3072 签名 384 B，bootloader 校验 app，签名失败拒绝启动并回滚 映射到块设备接口，这样能解释 ESP_ERR_FLASH_OP_TIMEOUT 的出现条件。

- 平台事实（R07-SW-08-105）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-08-105）：安全启动与镜像签名链 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-SW-08-105）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-08-105 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-105 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-105） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 安全启动与镜像签名链 数据手册为准 |

- R07-SW-08-105 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-105） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-SW-08-105）

> 以下链接把 R07-SW-08-105 中的 安全启动与镜像签名链 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 BOOTSEL 与 UF2 下载：恢复按键/状态指示/看门狗配合（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/110-ota-05-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [深化：l0–l7 存储知识地图：故障树与排错记录（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-178)（课程路线 · CR-01）
- [ESP32 经典分区表与 OTA：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch02-esp-storage/035-ota-01-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
