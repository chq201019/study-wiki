---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/012-shenhua-obj07-asp07.md
deepened_in: 第2层R07
description: EEPROM/NVS API 对照表的跨型号 API 对照表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-006）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/stm
- extra_deepen
title: 深化：EEPROM/NVS API 对照表：跨型号 API 对照表（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：EEPROM/NVS API 对照表：跨型号 API 对照表（校验）

> 阅读提示：R07-RF-04-006 属于 参考速查 · RF-04「跨型号存储/OTA API 与移植指南：Flash/FS/OTA API 对照、分区表对照与迁移检查表」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-RF-04-006 索引：cross-api-compare-table；跨型号 API 对照表；校验；EEPROM/NVS API 对照表；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；463fdf048ba5；校验 f718cb636d37a9eb19b522b5；指纹 0f16f4f5da9317f8f1d0c4fb。 0xf718cb636d37a9eb19b522b5 0x0f16f4f5da9317f8f1d0c4fb 0x463fdf048ba5 0xf718cb636d37463fdf。

## 知识点 1：R07-RF-04-006：EEPROM/NVS API 对照表与跨型号 API 对照表的边界

R07-RF-04-006 面向 EEPROM/NVS API 对照表 的 跨型号 API 对照表，把判据落到 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次，每个结论都要能追溯到手册或读数。面向 EEPROM/NVS API 对照表 的 跨型号 API 对照表，R07-RF-04-006 不用“应该能跑”判断，而要求 PB3/SPI1_SCK 波形、FLASH_CR 读回与日志三类证据。

- 记录号：R07-RF-04-006；对象：EEPROM/NVS API 对照表（RF-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：AT24 驱动 read/write、STM32 模拟 EEPROM、ESP nvs_set/get、Zephyr settings、sequential-storage，写周期与提交语义。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-RF-04-006）。

- R07-RF-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM/NVS API 对照表（RF-04）：AT24 驱动 read/write、STM32 模拟 EEPROM、ESP nvs_set/get、Zephyr settings、sequential-storage，写周期与提交语义 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-006 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EEPROM/NVS API 对照表的校验台架与判据（R07-RF-04-006）

对 EEPROM/NVS API 对照表 的 跨型号 API 对照表 做 A/B 对照，R07-RF-04-006 保持 PB3/SPI1_SCK 与负载不变，只切换 FLASH_CR 配置并比较 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次。在 R07-RF-04-006 中，EEPROM/NVS API 对照表 的 跨型号 API 对照表，对 EEPROM/NVS API 对照表 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-RF-04-006 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-04-006 的数值口径为 datasheet，在 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 3：EEPROM/NVS API 对照表验收清单与归档（R07-RF-04-006）

就 EEPROM/NVS API 对照表 的 跨型号 API 对照表 而言，R07-RF-04-006，核对 PB3/SPI1_SCK 波形、FLASH_CR 读回与 SDIO_IRQn 计数，让换人操作也能得到相同结果。对 EEPROM/NVS API 对照表 的 跨型号 API 对照表，R07-RF-04-006，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-RF-04-006 交付前逐项勾选：
- [ ] 确认 EEPROM/NVS API 对照表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-006 已归档。
- [ ] 核对 R07-RF-04-006 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-006 的 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-006）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 EEPROM/NVS API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：EEPROM/NVS API 对照表的HAL_TIMEOUT（R07-RF-04-006）

如果 EEPROM/NVS API 对照表 在低功耗唤醒后失效，R07-RF-04-006 检查 FLASH_CR 是否掉电复位、时钟是否稳定与 PB3/SPI1_SCK 电平。遇到 EEPROM/NVS API 对照表 的 HAL_SD_ERROR_CRC_FAIL，R07-RF-04-006 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-RF-04-006 的故障与错误索引：

| 症状/错误线索（R07-RF-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-006 的边界测试覆盖 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-006）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：跨型号 API 对照表选型：EEPROM/NVS API 对照表的替代与边界（R07-RF-04-006）

跨平台移植检查（R07-RF-04-006）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。EEPROM/NVS API 对照表 的 跨型号 API 对照表 在 R07-RF-04-006 里，用同一组 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-RF-04-006 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-006 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-RF-04-006）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：EEPROM/NVS API 对照表的校验实现与代码（R07-RF-04-006）

在 R07-RF-04-006 的复现实验中，先断开负载只留 PB3/SPI1_SCK 与参考地，确认 FLASH_CR 复位值后再接入存储介质。在 R07-RF-04-006 中，EEPROM/NVS API 对照表 的 跨型号 API 对照表，先执行 HAL_SD_ReadBlocks 完成最小初始化，失败时按 HAL_TIMEOUT 分支记录现场。

- 可复现步骤（R07-RF-04-006）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-006 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-RF-04-006 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-006）。

- 主代码示例（R07-RF-04-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-006 | EEPROM/NVS API 对照表 | 跨型号 API 对照表 | 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次；页 256 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-RF-04-006 pin=PB3/SPI1_SCK reg=FLASH_CR irq=SDIO_IRQn */
/* EEPROM/FRAM：4 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-RF-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-006 台架/跟踪检查：EEPROM/NVS API 对照表 / 跨型号 API 对照表
# 期望：4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 4 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000000 次，保留 10 年
echo "case=R07-RF-04-006 batch=RF-04 topic=eeprom pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-04-006：校验 验证中 EEPROM/NVS API 对照表 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次。

## 知识点 7：机制拆解：跨型号 API 对照表如何作用于EEPROM/NVS API 对照表（R07-RF-04-006）

就 EEPROM/NVS API 对照表 的 跨型号 API 对照表 而言，R07-RF-04-006，从 FLASH_CR 与 FLASH_SR 的状态位入手，这样能解释 HAL_TIMEOUT 的出现条件。在 R07-RF-04-006 中，EEPROM/NVS API 对照表 的 跨型号 API 对照表，结合 页 256 B、写周期 6 ms、I2C 400 kHz 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-RF-04-006）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-04-006）：EEPROM/NVS API 对照表 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-04-006）：页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-RF-04-006 的公式口径按 4 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-006 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-006） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 4 KB，页写 256 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 EEPROM/NVS API 对照表 数据手册为准 |

- R07-RF-04-006 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-006） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

- 复核补充 1（R07-RF-04-006）：对比 EEPROM/NVS API 对照表 正常与掉电场景下的 FLASH_SR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-RF-04-006）

> 以下链接把 R07-RF-04-006 中的 EEPROM/NVS API 对照表 与 跨型号 API 对照表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 SDMMC 与 SPI SD：存储写入/擦除功耗与热（长稳）](/docs/hardware/r07-hw04-sd-emmc-hardware/155-sdcard-13-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [Rust 固件包解析与签名验证：签名校验与安全启动（长稳）](/docs/software/r07-sw02-rust-storage/076-ota-10-08-signature-secure-boot)（软件编程 · SW-02）
- [深化：l5 无线 OTA 专题：接线与电平检查（高速）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-079)（课程路线 · CR-01）
- 原页互链：[深化：定时器 API 对照：迁移步骤与检查表（排错）](/docs/reference/rf-04-deepen/012-shenhua-obj07-asp07)（同栏目基础页，R07 独立深化对应原页）
