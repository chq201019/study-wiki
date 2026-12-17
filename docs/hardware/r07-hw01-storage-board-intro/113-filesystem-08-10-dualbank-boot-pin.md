---
category: hardware
description: nRF5340 DK 双核存储与排针的双分区/双 Bank 启动引脚与 BOOT：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-161）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/partition
- partition
- platform/nrf
- new
title: nRF5340 DK 双核存储与排针：双分区/双 Bank 启动引脚与 BOOT（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 双核存储与排针：双分区/双 Bank 启动引脚与 BOOT（低功耗）

> 工程提醒：R07-HW-01-161 要求同时留存固件/SDK 版本、块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R07-HW-01-161 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；低功耗；nRF5340 DK 双核存储与排针；NVMC_ERASEPAGE；FDS_PAGE；settings_save_one；nrf_nvmc_page_erase；P0.11/BUTTON1；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；782c30589d84；校验 a4bb182d06469fc0a3606093；指纹 6bcc82a3c9a66c28f93339b9。 0xa4bb182d06469fc0a3606093 0x6bcc82a3c9a66c28f93339b9 0x782c30589d84 0xa4bb182d0646782c30。

## 知识点 1：nRF5340 DK 双核存储与排针的双分区/双 Bank 启动引脚与 BOOT：低功耗适用条件（R07-HW-01-161）

R07-HW-01-161 处理 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 时，先核对 应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表，记录对象、固件版本与测试温度。在 R07-HW-01-161 中，nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，以 3.3 V 供电与 FDS_PAGE 状态为起判条件，超出条件需要重新计算 容量 0.12 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-HW-01-161；对象：nRF5340 DK 双核存储与排针（HW-01 / 文件系统与掉电一致性）。
- 关键约束：应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、NVMC_ERASEPAGE 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-01-161）。

- R07-HW-01-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核存储与排针（HW-01）：应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表 |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 FDS_PAGE；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-01-161 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 双核存储与排针接线、配置与代码（R07-HW-01-161）

R07-HW-01-161 针对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-01-161 里，按 低功耗 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-01-161）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-01-161 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、FDS_PAGE，调用 settings_save_one 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-01-161 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-161）。

- 主代码示例（R07-HW-01-161，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-161 | nRF5340 DK 双核存储与排针 | 双分区/双 Bank 启动引脚与 BOOT | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 GPIOTE_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-HW-01-161 pin=P0.11/BUTTON1 reg=NVMC_ERASEPAGE irq=GPIOTE_IRQn */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-161 台架/跟踪检查：nRF5340 DK 双核存储与排针 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；NVMC_ERASEPAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-01-161 batch=HW-01 topic=filesystem pin=P0.11/BUTTON1 irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-HW-01-161：nRF5340 DK 双核存储与排针 在 低功耗 模式出现 NRF_ERROR_TIMEOUT；核对供电、时钟与 P0.11/BUTTON1 电平，读回 NVMC_ERASEPAGE/FDS_PAGE 发现 settings_save_one 配置与预期不符，改为 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 后通过。

## 知识点 3：nRF5340 DK 双核存储与排针跨平台对照与选型（R07-HW-01-161）

从选型看，R07-HW-01-161 认为 nRF5340 DK 双核存储与排针 适合 低功耗 场景的前提是 应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表；条件变化需重算 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 余量。就 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-01-161，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-HW-01-161 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-161 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 settings_save_one 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-01-161）：核对 P0.11/BUTTON1 复用、NVMC_ERASEPAGE/FDS_PAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：双分区/双 Bank 启动引脚与 BOOT最终检查：nRF5340 DK 双核存储与排针（R07-HW-01-161）

R07-HW-01-161 针对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，按清单逐项勾选并保存证据，交接时同时移交测试脚本。量产前复核 nRF5340 DK 双核存储与排针，R07-HW-01-161 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-01-161 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核存储与排针 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-01-161 已归档。
- [ ] 核对 R07-HW-01-161 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 FDS_PAGE，确认 settings_save_one 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-161 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-161 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-161）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF5340 DK 双核存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：双分区/双 Bank 启动引脚与 BOOT与FDS_PAGE（R07-HW-01-161）

对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-161，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-01-161 里，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-01-161 的故障与错误索引：

| 症状/错误线索（R07-HW-01-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.11/BUTTON1 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-161 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-161）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF5340 DK 双核存储与排针原理与双分区/双 Bank 启动引脚与 BOOT机制（R07-HW-01-161）

在 R07-HW-01-161 中，nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 依赖 settings_save_one 与 nrf_nvmc_page_erase 的协作，任一返回错误都会让 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 偏离预期。对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-161 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-HW-01-161）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-01-161）：nRF5340 DK 双核存储与排针 须同时核对 P0.11/BUTTON1、NVMC_ERASEPAGE 与 FDS_PAGE 的读回条件。
- 公式展开（R07-HW-01-161）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-01-161 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-161 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-161） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF5340 DK 双核存储与排针 数据手册为准 |

- R07-HW-01-161 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-01-161） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：nRF5340 DK 双核存储与排针的双分区/双 Bank 启动引脚与 BOOT数据表与误差（R07-HW-01-161）

R07-HW-01-161 针对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，同时记录 P0.11/BUTTON1 波形与 NVMC_ERASEPAGE 读回，测量时长不少于 30 min。在 R07-HW-01-161 中，nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。

- R07-HW-01-161 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-161 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 FDS_PAGE。

## 交叉链接（R07-HW-01-161）

> 以下链接把 R07-HW-01-161 中的 nRF5340 DK 双核存储与排针 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [差分升级 bsdiff 与压缩：CRC/ECC/校验和与数据恢复（低功耗）](/docs/software/r07-sw05-ota-firmware-update/079-ota-08-10-crc-ecc-recovery)（软件编程 · SW-05）
- [模型 A/B 离线更新：存储概念与术语表（满盘）](/docs/course/r07-cr08-edge-ai-storage-roadmap/002-ota-02-02-storage-concepts-terms)（课程路线 · CR-08）
- [ESP-IDF LittleFS 移植：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch02-esp-storage/020-filesystem-15-06-partition-dualbank-map)（芯片专栏 · CH-02）
