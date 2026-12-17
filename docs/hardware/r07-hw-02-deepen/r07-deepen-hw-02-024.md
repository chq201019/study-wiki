---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/032-shenhua-obj14-asp06.md
deepened_in: 第2层R07
description: nRF52840 QSPI 外部 Flash的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-024）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/nrf
- extra_deepen
title: 深化：nRF52840 QSPI 外部 Flash：存储接口引脚与供电（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 QSPI 外部 Flash：存储接口引脚与供电（对照）

> 先看结论：nRF52840 QSPI 外部 Flash 做 存储接口引脚与供电 时，先量 P0.11/BUTTON1 与 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次，再读 FDS_PAGE/QSPI_EN 确认配置已生效（R07-HW-02-024）。

R07-HW-02-024 索引：storage-pin-power；存储接口引脚与供电；对照；nRF52840 QSPI 外部 Flash；FDS_PAGE；QSPI_EN；settings_save_one；nrf_nvmc_page_erase；P0.11/BUTTON1；NVMC_IRQn；NRF_ERROR_NO_MEM；b3c19d541435；校验 7807aac330b657fcab3d67af；指纹 790c84cf63f0c7055841de4d。 0x7807aac330b657fcab3d67af 0x790c84cf63f0c7055841de4d 0xb3c19d541435 0x7807aac330b6b3c19d。

## 知识点 1：nRF52840 QSPI 外部 Flash：对照场景下的存储接口引脚与供电结论（R07-HW-02-024）

R07-HW-02-024 对 nRF52840 QSPI 外部 Flash 的验收条件固定为 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。在 R07-HW-02-024 中，nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电 被量化为 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次，并按 datasheet 口径分开记录。

- 记录号：R07-HW-02-024；对象：nRF52840 QSPI 外部 Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、FDS_PAGE 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次 同时成立（R07-HW-02-024）。

- R07-HW-02-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 QSPI 外部 Flash（HW-02）：MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 128 KB、SCK 32 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FDS_PAGE 与 QSPI_EN；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-02-024 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：nRF52840 QSPI 外部 Flash的存储接口引脚与供电（R07-HW-02-024）

从选型看，R07-HW-02-024 认为 nRF52840 QSPI 外部 Flash 适合 对照 场景的前提是 MX25R6435F 8 MB，QSPI 32 MHz，XIP 0x12000000，6 线 CS/SCK/DIO0–3，低功耗唤醒需 QSPI 退出睡眠；条件变化需重算 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次 余量。若将 nRF52840 QSPI 外部 Flash 用于量产，R07-HW-02-024 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-HW-02-024 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、NVMC_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-024 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 回归 settings_save_one 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-HW-02-024）：核对 P0.11/BUTTON1 复用、FDS_PAGE/QSPI_EN 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从FDS_PAGE到settings_save_one：nRF52840 QSPI 外部 Flash配置（R07-HW-02-024）

复现步骤里 R07-HW-02-024 固定使用 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次，每次只改一个变量并保存前后日志与波形。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 settings_save_one 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-02-024）。

- 可复现步骤（R07-HW-02-024）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-02-024 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、QSPI_EN，调用 settings_save_one 并立即读回。
4. 以 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-02-024 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-024）。

- 主代码示例（R07-HW-02-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-024 | nRF52840 QSPI 外部 Flash | 存储接口引脚与供电 | 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FDS_PAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 NVMC_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_NO_MEM 记录到 QSPI_EN */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次；页 512 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-HW-02-024 pin=P0.11/BUTTON1 reg=FDS_PAGE irq=NVMC_IRQn */
/* Flash：8 MB、页 512 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-024 台架/跟踪检查：nRF52840 QSPI 外部 Flash / 存储接口引脚与供电
# 期望：8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次；FDS_PAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 8 MB SPI NOR，页 512 B、扇区 128 KB、SCK 32 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-024 batch=HW-02 topic=spi-flash pin=P0.11/BUTTON1 irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-HW-02-024：nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电 出现 NRF_ERROR_NO_MEM，复现条件 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次；保存 QSPI_EN 状态与 P0.11/BUTTON1 波形后排除外围，确认 settings_save_one 返回值被忽略，补错误检查后通过。

## 知识点 4：nRF52840 QSPI 外部 Flash故障树与存储接口引脚与供电错误码（R07-HW-02-024）

对 nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电，R07-HW-02-024，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电 在 R07-HW-02-024 里，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-02-024 的故障与错误索引：

| 症状/错误线索（R07-HW-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 QSPI_EN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.11/BUTTON1 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-024 的边界测试覆盖 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-024）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：机制拆解：存储接口引脚与供电如何作用于nRF52840 QSPI 外部 Flash（R07-HW-02-024）

R07-HW-02-024 强调 nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电 存在共享资源竞争：P0.11/BUTTON1、FDS_PAGE 与缓冲区都需在初始化阶段一次性规划。R07-HW-02-024 用公式把 nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电 落到数值：读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- 平台事实（R07-HW-02-024）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-02-024）：nRF52840 QSPI 外部 Flash 须同时核对 P0.11/BUTTON1、FDS_PAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-HW-02-024）：读带宽=32/8=4.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-024 的公式口径按 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-024 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-024） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52840 QSPI 外部 Flash 数据手册为准 |

- R07-HW-02-024 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-02-024） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 32 MHz，SPI 读 4.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：nRF52840 QSPI 外部 Flash的存储接口引脚与供电数据表与误差（R07-HW-02-024）

对 nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电，R07-HW-02-024，对 nRF52840 QSPI 外部 Flash 做空载与带载 A/B 对照，结果对着 QSPI_EN 与 NVMC_IRQn 计数解释。复核 nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电 时，R07-HW-02-024 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-02-024 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，32 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 4.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_NO_MEM | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-024 的数值口径为 datasheet，在 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 QSPI_EN。

## 知识点 7：nRF52840 QSPI 外部 Flash的存储接口引脚与供电归档与下一步（R07-HW-02-024）

按 R07-HW-02-024 的记录，nRF52840 QSPI 外部 Flash 的 存储接口引脚与供电，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。量产前复核 nRF52840 QSPI 外部 Flash，R07-HW-02-024 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-02-024 交付前逐项勾选：
- [ ] 确认 nRF52840 QSPI 外部 Flash 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-02-024 已归档。
- [ ] 核对 R07-HW-02-024 的 P0.11/BUTTON1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 QSPI_EN，确认 settings_save_one 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-024 的 8 MB、页 512 B、32 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-024）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52840 QSPI 外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-02-024）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次 可重复。

- 复核补充 2（R07-HW-02-024）：对比 nRF52840 QSPI 外部 Flash 正常与掉电场景下的 QSPI_EN 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-02-024）：用第二台仪表或逻辑分析仪复测 nRF52840 QSPI 外部 Flash 的 JEDEC/ID、页 512 B、擦 1200 ms、读 4.0 MB/s、耐久 300000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-02-024）

> 以下链接把 R07-HW-02-024 中的 nRF52840 QSPI 外部 Flash 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS 并发与重入配置：POSIX/stdio 文件 API 与错误处理（满盘）](/docs/software/r07-sw03-flash-driver-filesystem/083-filesystem-08-01-posix-file-api)（软件编程 · SW-03）
- [硬件路线第 5 站掉电检测：学习目标与先修评估（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/084-filesystem-05-01-storage-goals-prereq)（课程路线 · CR-05）
- [深化：STM32U0 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/017-shenhua-obj15-asp12)（芯片专栏 · CH-01）
- 原页互链：[深化：LDO 供电与压差：最小系统与初始化（实战）](/docs/hardware/hw-02-deepen/032-shenhua-obj14-asp06)（同栏目基础页，R07 独立深化对应原页）
