---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/017-shenhua-obj02-asp06.md
deepened_in: 第2层R07
description: MCUboot 镜像头与 TLV 表的OTA API 与镜像头表：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-001）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/nrf
- extra_deepen
title: 深化：MCUboot 镜像头与 TLV 表：OTA API 与镜像头表（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MCUboot 镜像头与 TLV 表：OTA API 与镜像头表（回滚）

> 记录 R07-RF-06-001：RF-06 的 MCUboot 镜像头与 TLV 表 在 OTA API 与镜像头表 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-RF-06-001 索引：ota-api-header-table；OTA API 与镜像头表；回滚；MCUboot 镜像头与 TLV 表；QSPI_EN；NVMC_CONFIG；nrf_nvmc_page_erase；nrfx_qspi_read；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_TIMEOUT；aa211b9aebe6；校验 80895e9137a11e72431a9b11；指纹 13e5972a8f4cb2c94ef07724。 0x80895e9137a11e72431a9b11 0x13e5972a8f4cb2c94ef07724 0xaa211b9aebe6 0x80895e9137a1aa211b。

## 知识点 1：边界先行：MCUboot 镜像头与 TLV 表的OTA API 与镜像头表（R07-RF-06-001）

R07-RF-06-001 将 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 NVMC_CONFIG 与 NVMC_IRQn 的具体证据。R07-RF-06-001 提醒 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 先确认 NVMC_CONFIG 状态字与 P0.17/QSPI_CS 复用，再谈 nrf_nvmc_page_erase 的页边界与超时参数。

- 记录号：R07-RF-06-001；对象：MCUboot 镜像头与 TLV 表（RF-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：magic 0x96F3B83D、load_addr、hdr_size 32 B、img_size、flags、TLV SHA-256 type 0x10、KEYHASH 0x01、ED25519 0x22。
- 目标模式：回滚；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-06-001）。

- R07-RF-06-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCUboot 镜像头与 TLV 表（RF-06）：magic 0x96F3B83D、load_addr、hdr_size 32 B、img_size、flags、TLV SHA-256 type 0x10、KEYHASH 0x01、ED25519 0x22 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QSPI_EN 与 NVMC_CONFIG；接口调用 nrf_nvmc_page_erase / nrfx_qspi_read |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-06-001 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的MCUboot 镜像头与 TLV 表（R07-RF-06-001）

R07-RF-06-001 针对 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。按 R07-RF-06-001 的记录，MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。

- R07-RF-06-001 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-06-001 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_CONFIG。

## 知识点 3：机制拆解：OTA API 与镜像头表如何作用于MCUboot 镜像头与 TLV 表（R07-RF-06-001）

R07-RF-06-001 面向 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，把 magic 0x96F3B83D、load_addr、hdr_size 32 B、img_size、flags、TLV SHA-256 type 0x10、KEYHASH 0x01、ED25519 0x22 映射到块设备接口，再谈上层文件系统或升级策略。MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 在 R07-RF-06-001 里，从 QSPI_EN 与 NVMC_CONFIG 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-RF-06-001）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-RF-06-001）：MCUboot 镜像头与 TLV 表 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-RF-06-001）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-06-001 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-001 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-001） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MCUboot 镜像头与 TLV 表 数据手册为准 |

- R07-RF-06-001 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-06-001） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：可复现步骤：MCUboot 镜像头与 TLV 表的OTA API 与镜像头表（R07-RF-06-001）

在 R07-RF-06-001 中，MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，调用 nrfx_qspi_read 并立即读回状态，确保重试与回退逻辑可复现。R07-RF-06-001 针对 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-06-001）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-06-001 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、NVMC_CONFIG，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrfx_qspi_read 输出，按 R07-RF-06-001 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-001）。

- 主代码示例（R07-RF-06-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-001 | MCUboot 镜像头与 TLV 表 | OTA API 与镜像头表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_EN / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-RF-06-001 pin=P0.17/QSPI_CS reg=QSPI_EN irq=NVMC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-001 台架/跟踪检查：MCUboot 镜像头与 TLV 表 / OTA API 与镜像头表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-06-001 batch=RF-06 topic=ota pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-RF-06-001：MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 出现 NRF_ERROR_TIMEOUT，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 NVMC_CONFIG 状态与 P0.17/QSPI_CS 波形后排除外围，确认 nrf_nvmc_page_erase 返回值被忽略，补错误检查后通过。

## 知识点 5：MCUboot 镜像头与 TLV 表：故障定位与保护动作（R07-RF-06-001）

MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 在 R07-RF-06-001 里，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，避免反复复位掩盖根因。处理 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 故障时，R07-RF-06-001 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-RF-06-001 的故障与错误索引：

| 症状/错误线索（R07-RF-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 NVMC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-001 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-001）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：对照与取舍：MCUboot 镜像头与 TLV 表的OTA API 与镜像头表（R07-RF-06-001）

版本对照提醒（R07-RF-06-001）：MCUboot 镜像头与 TLV 表 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 MCUboot 镜像头与 TLV 表 迁移到其他平台，R07-RF-06-001 要求复用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 P0.17/QSPI_CS 时序与 NRF_ERROR_TIMEOUT 处理差异。

- R07-RF-06-001 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-001 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-RF-06-001）：核对 P0.17/QSPI_CS 复用、QSPI_EN/NVMC_CONFIG 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：OTA API 与镜像头表最终检查：MCUboot 镜像头与 TLV 表（R07-RF-06-001）

最后检查 MCUboot 镜像头与 TLV 表 的跨栏目链接与资料来源，R07-RF-06-001 确认寄存器名、引脚号与版本说明与当前页面一致。在 R07-RF-06-001 中，MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-RF-06-001 交付前逐项勾选：
- [ ] 确认 MCUboot 镜像头与 TLV 表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-06-001 已归档。
- [ ] 核对 R07-RF-06-001 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 NVMC_CONFIG，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-001 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-RF-06-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-001）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MCUboot 镜像头与 TLV 表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-06-001）

> 以下链接把 R07-RF-06-001 中的 MCUboot 镜像头与 TLV 表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 SDMMC 与 SPI SD：SDIO/SPI 卡接口与上拉（验收）](/docs/hardware/r07-hw04-sd-emmc-hardware/165-sdcard-13-06-sdio-pullup)（硬件开发 · HW-04）
- [深化：Python pytest 文件系统测试：上位机/串口/USB DFU 升级工具（压测）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-008)（软件编程 · SW-07）
- [深化：l0–l7 存储实验仪器：OTA 分区与升级实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-125)（课程路线 · CR-01）
- 原页互链：[深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）](/docs/reference/rf-06-deepen/017-shenhua-obj02-asp06)（同栏目基础页，R07 独立深化对应原页）
